CREATE OR REPLACE VIEW vw_health_scores_latest AS
WITH ranked_scores AS (
    SELECT
        s.*,
        ROW_NUMBER() OVER (PARTITION BY s.symbol ORDER BY s.computed_at DESC) AS rn
    FROM fact_ml_scores s
)
SELECT
    c.symbol,
    c.company_name,
    c.sector,
    c.sub_sector,
    r.computed_at,
    r.overall_score,
    r.profitability_score,
    r.growth_score,
    r.leverage_score,
    r.cashflow_score,
    r.dividend_score,
    r.trend_score,
    r.health_label
FROM ranked_scores r
JOIN dim_company c ON c.symbol = r.symbol
WHERE r.rn = 1;

CREATE OR REPLACE VIEW vw_profitability_trends AS
SELECT
    c.symbol,
    c.company_name,
    c.sector,
    y.year_label,
    y.fiscal_year,
    y.sort_order,
    p.sales,
    p.operating_profit,
    p.opm_pct,
    p.net_profit,
    p.net_profit_margin_pct,
    p.eps,
    p.return_on_assets,
    p.interest_coverage,
    LAG(p.sales) OVER (PARTITION BY p.symbol ORDER BY y.sort_order) AS prior_sales,
    LAG(p.net_profit) OVER (PARTITION BY p.symbol ORDER BY y.sort_order) AS prior_net_profit,
    ((p.sales / NULLIF(LAG(p.sales) OVER (PARTITION BY p.symbol ORDER BY y.sort_order), 0)) - 1) * 100 AS yoy_sales_growth_pct,
    ((p.net_profit / NULLIF(LAG(p.net_profit) OVER (PARTITION BY p.symbol ORDER BY y.sort_order), 0)) - 1) * 100 AS yoy_profit_growth_pct
FROM fact_profit_loss p
JOIN dim_company c ON c.symbol = p.symbol
JOIN dim_year y ON y.year_id = p.year_id
WHERE COALESCE(y.is_ttm, false) = false;

CREATE OR REPLACE VIEW vw_cashflow_quality AS
SELECT
    c.symbol,
    c.company_name,
    c.sector,
    y.year_label,
    y.fiscal_year,
    y.sort_order,
    cf.operating_activity,
    cf.investing_activity,
    cf.financing_activity,
    cf.net_cash_flow,
    cf.free_cash_flow,
    cf.cash_conversion_ratio,
    p.net_profit,
    p.sales,
    CASE
        WHEN cf.free_cash_flow > 0 AND cf.cash_conversion_ratio >= 1 THEN 'Strong'
        WHEN cf.free_cash_flow > 0 AND cf.cash_conversion_ratio > 0 THEN 'Healthy'
        WHEN cf.free_cash_flow <= 0 AND cf.operating_activity > 0 THEN 'Watch'
        ELSE 'Weak'
    END AS cashflow_quality_label
FROM fact_cash_flow cf
JOIN dim_company c ON c.symbol = cf.symbol
JOIN dim_year y ON y.year_id = cf.year_id
LEFT JOIN fact_profit_loss p ON p.symbol = cf.symbol AND p.year_id = cf.year_id
WHERE COALESCE(y.is_ttm, false) = false;

CREATE OR REPLACE VIEW vw_company_financial_summary AS
WITH latest_year AS (
    SELECT
        p.symbol,
        p.year_id,
        ROW_NUMBER() OVER (PARTITION BY p.symbol ORDER BY y.sort_order DESC) AS rn
    FROM fact_profit_loss p
    JOIN dim_year y ON y.year_id = p.year_id
    WHERE COALESCE(y.is_ttm, false) = false
)
SELECT
    c.symbol,
    c.company_name,
    c.sector,
    c.sub_sector,
    y.year_label AS latest_year,
    p.sales,
    p.operating_profit,
    p.opm_pct,
    p.net_profit,
    p.net_profit_margin_pct,
    p.eps,
    p.dividend_payout_pct,
    b.total_assets,
    b.borrowings,
    b.debt_to_equity,
    b.equity_ratio,
    cf.operating_activity,
    cf.free_cash_flow,
    cf.cash_conversion_ratio,
    h.overall_score,
    h.health_label
FROM latest_year ly
JOIN dim_company c ON c.symbol = ly.symbol
JOIN dim_year y ON y.year_id = ly.year_id
LEFT JOIN fact_profit_loss p ON p.symbol = ly.symbol AND p.year_id = ly.year_id
LEFT JOIN fact_balance_sheet b ON b.symbol = ly.symbol AND b.year_id = ly.year_id
LEFT JOIN fact_cash_flow cf ON cf.symbol = ly.symbol AND cf.year_id = ly.year_id
LEFT JOIN vw_health_scores_latest h ON h.symbol = ly.symbol
WHERE ly.rn = 1;

CREATE OR REPLACE VIEW vw_sector_scorecard AS
SELECT
    c.sector,
    COUNT(*) AS company_count,
    AVG(h.overall_score) AS avg_overall_score,
    AVG(h.profitability_score) AS avg_profitability_score,
    AVG(h.growth_score) AS avg_growth_score,
    AVG(h.leverage_score) AS avg_leverage_score,
    AVG(h.cashflow_score) AS avg_cashflow_score,
    SUM(CASE WHEN h.health_label IN ('EXCELLENT', 'GOOD') THEN 1 ELSE 0 END) AS strong_company_count,
    SUM(CASE WHEN h.health_label IN ('WEAK', 'POOR') THEN 1 ELSE 0 END) AS weak_company_count
FROM dim_company c
LEFT JOIN vw_health_scores_latest h ON h.symbol = c.symbol
GROUP BY c.sector;
