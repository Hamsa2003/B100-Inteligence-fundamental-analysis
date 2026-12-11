CREATE TABLE IF NOT EXISTS dim_sector (
    sector_id INTEGER PRIMARY KEY,
    sector_name VARCHAR(100) UNIQUE NOT NULL,
    sector_code VARCHAR(50),
    description TEXT
);

CREATE TABLE IF NOT EXISTS dim_health_label (
    label_id INTEGER PRIMARY KEY,
    label_name VARCHAR(20) UNIQUE NOT NULL,
    min_score NUMERIC(8,2) NOT NULL,
    max_score NUMERIC(8,2) NOT NULL,
    color_hex VARCHAR(7) NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_year (
    year_id INTEGER PRIMARY KEY,
    year_label VARCHAR(20) UNIQUE NOT NULL,
    fiscal_year INTEGER,
    quarter VARCHAR(10),
    is_ttm BOOLEAN DEFAULT FALSE,
    is_half_year BOOLEAN DEFAULT FALSE,
    sort_order INTEGER
);

CREATE TABLE IF NOT EXISTS dim_company (
    symbol VARCHAR(20) PRIMARY KEY,
    company_name VARCHAR(255),
    sector VARCHAR(100),
    sub_sector VARCHAR(100),
    company_logo TEXT,
    website TEXT,
    nse_url TEXT,
    bse_url TEXT,
    face_value NUMERIC(18,4),
    book_value NUMERIC(18,4),
    about_company TEXT
);

CREATE TABLE IF NOT EXISTS fact_balance_sheet (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    year_id INTEGER REFERENCES dim_year(year_id),
    equity_capital NUMERIC(20,4),
    reserves NUMERIC(20,4),
    borrowings NUMERIC(20,4),
    other_liabilities NUMERIC(20,4),
    total_liabilities NUMERIC(20,4),
    fixed_assets NUMERIC(20,4),
    cwip NUMERIC(20,4),
    investments NUMERIC(20,4),
    other_assets NUMERIC(20,4),
    total_assets NUMERIC(20,4),
    debt_to_equity NUMERIC(20,6),
    equity_ratio NUMERIC(20,6),
    book_value_per_share NUMERIC(20,6),
    PRIMARY KEY (symbol, year_id)
);

CREATE TABLE IF NOT EXISTS fact_profit_loss (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    year_id INTEGER REFERENCES dim_year(year_id),
    sales NUMERIC(20,4),
    expenses NUMERIC(20,4),
    operating_profit NUMERIC(20,4),
    opm_pct NUMERIC(12,4),
    other_income NUMERIC(20,4),
    interest NUMERIC(20,4),
    depreciation NUMERIC(20,4),
    profit_before_tax NUMERIC(20,4),
    tax_pct NUMERIC(12,4),
    net_profit NUMERIC(20,4),
    eps NUMERIC(20,4),
    dividend_payout_pct NUMERIC(12,4),
    net_profit_margin_pct NUMERIC(12,4),
    expense_ratio_pct NUMERIC(12,4),
    interest_coverage NUMERIC(20,6),
    asset_turnover NUMERIC(20,6),
    return_on_assets NUMERIC(12,4),
    PRIMARY KEY (symbol, year_id)
);

CREATE TABLE IF NOT EXISTS fact_cash_flow (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    year_id INTEGER REFERENCES dim_year(year_id),
    operating_activity NUMERIC(20,4),
    investing_activity NUMERIC(20,4),
    financing_activity NUMERIC(20,4),
    net_cash_flow NUMERIC(20,4),
    free_cash_flow NUMERIC(20,4),
    cash_conversion_ratio NUMERIC(20,6),
    PRIMARY KEY (symbol, year_id)
);

CREATE TABLE IF NOT EXISTS fact_analysis (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    period_label VARCHAR(10),
    compounded_sales_growth_pct NUMERIC(12,4),
    compounded_profit_growth_pct NUMERIC(12,4),
    stock_price_cagr_pct NUMERIC(12,4),
    roe_pct NUMERIC(12,4),
    PRIMARY KEY (symbol, period_label)
);

CREATE TABLE IF NOT EXISTS fact_ml_scores (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    computed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    overall_score NUMERIC(8,4),
    profitability_score NUMERIC(8,4),
    growth_score NUMERIC(8,4),
    leverage_score NUMERIC(8,4),
    cashflow_score NUMERIC(8,4),
    dividend_score NUMERIC(8,4),
    trend_score NUMERIC(8,4),
    health_label VARCHAR(20),
    PRIMARY KEY (symbol, computed_at)
);

CREATE TABLE IF NOT EXISTS fact_pros_cons (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    is_pro BOOLEAN NOT NULL,
    category VARCHAR(100),
    text TEXT NOT NULL,
    source VARCHAR(20) DEFAULT 'MANUAL',
    confidence NUMERIC(8,4),
    generated_at TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (symbol, text, is_pro)
);

CREATE TABLE IF NOT EXISTS fact_documents (
    symbol VARCHAR(20) REFERENCES dim_company(symbol),
    year_id INTEGER REFERENCES dim_year(year_id),
    annual_report_url TEXT,
    PRIMARY KEY (symbol, year_id, annual_report_url)
);

CREATE INDEX IF NOT EXISTS idx_dim_company_sector ON dim_company(sector);
CREATE INDEX IF NOT EXISTS idx_fact_profit_loss_year ON fact_profit_loss(year_id);
CREATE INDEX IF NOT EXISTS idx_fact_balance_sheet_year ON fact_balance_sheet(year_id);
CREATE INDEX IF NOT EXISTS idx_fact_cash_flow_year ON fact_cash_flow(year_id);
