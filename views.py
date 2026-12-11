from __future__ import annotations

from django.db import connection
from django.shortcuts import render
from drf_spectacular.utils import OpenApiParameter, OpenApiTypes, extend_schema
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import CompanySummarySerializer, HealthScoreSerializer, SectorScorecardSerializer


def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def fetch_all(sql: str, params: list | None = None):
    with connection.cursor() as cursor:
        cursor.execute(sql, params or [])
        return dictfetchall(cursor)


def fetch_one(sql: str, params: list | None = None):
    rows = fetch_all(sql, params)
    return rows[0] if rows else None


class ApiRoot(APIView):
    @extend_schema(responses={200: OpenApiTypes.OBJECT})
    def get(self, request):
        return Response(
            {
                "companies": request.build_absolute_uri("/api/v1/companies/"),
                "health_scores": request.build_absolute_uri("/api/v1/health-scores/"),
                "sectors": request.build_absolute_uri("/api/v1/sectors/"),
                "docs": request.build_absolute_uri("/api/docs/"),
            }
        )


class CompanySummaryListAPI(APIView):
    @extend_schema(
        parameters=[
            OpenApiParameter("sector", OpenApiTypes.STR, OpenApiParameter.QUERY),
            OpenApiParameter("search", OpenApiTypes.STR, OpenApiParameter.QUERY),
            OpenApiParameter("limit", OpenApiTypes.INT, OpenApiParameter.QUERY),
        ],
        responses=CompanySummarySerializer(many=True),
    )
    def get(self, request):
        sector = request.query_params.get("sector")
        search = request.query_params.get("search")
        limit = min(int(request.query_params.get("limit", 100)), 500)
        where = []
        params: list = []
        if sector:
            where.append("sector = %s")
            params.append(sector)
        if search:
            where.append("(symbol ILIKE %s OR company_name ILIKE %s)")
            params.extend([f"%{search}%", f"%{search}%"])
        where_sql = f"WHERE {' AND '.join(where)}" if where else ""
        params.append(limit)
        rows = fetch_all(
            f"""
            SELECT *
            FROM vw_company_financial_summary
            {where_sql}
            ORDER BY overall_score DESC NULLS LAST, symbol
            LIMIT %s
            """,
            params,
        )
        return Response(CompanySummarySerializer(rows, many=True).data)


class CompanySummaryDetailAPI(APIView):
    @extend_schema(responses=CompanySummarySerializer)
    def get(self, request, symbol: str):
        row = fetch_one("SELECT * FROM vw_company_financial_summary WHERE symbol = %s", [symbol.upper()])
        if not row:
            return Response({"detail": "Company not found."}, status=404)
        return Response(CompanySummarySerializer(row).data)


class CompanyProfitabilityAPI(APIView):
    @extend_schema(responses={200: OpenApiTypes.OBJECT})
    def get(self, request, symbol: str):
        rows = fetch_all("SELECT * FROM vw_profitability_trends WHERE symbol = %s ORDER BY sort_order", [symbol.upper()])
        return Response(rows)


class CompanyCashflowAPI(APIView):
    @extend_schema(responses={200: OpenApiTypes.OBJECT})
    def get(self, request, symbol: str):
        rows = fetch_all("SELECT * FROM vw_cashflow_quality WHERE symbol = %s ORDER BY sort_order", [symbol.upper()])
        return Response(rows)


class CompanyChartsAPI(APIView):
    @extend_schema(responses={200: OpenApiTypes.OBJECT})
    def get(self, request, symbol: str):
        symbol = symbol.upper()
        profitability = fetch_all(
            """
            SELECT y.year_label, y.sort_order, p.sales, p.net_profit, p.opm_pct, p.eps, p.dividend_payout_pct
            FROM fact_profit_loss p
            JOIN dim_year y ON y.year_id = p.year_id
            WHERE p.symbol = %s AND COALESCE(y.is_ttm, false) = false
            ORDER BY y.sort_order
            """,
            [symbol],
        )
        balance_sheet = fetch_all(
            """
            SELECT y.year_label, y.sort_order, b.borrowings, b.reserves, b.debt_to_equity, b.equity_ratio
            FROM fact_balance_sheet b
            JOIN dim_year y ON y.year_id = b.year_id
            WHERE b.symbol = %s AND COALESCE(y.is_ttm, false) = false
            ORDER BY y.sort_order
            """,
            [symbol],
        )
        cashflow = fetch_all(
            """
            SELECT year_label, sort_order, operating_activity, investing_activity, financing_activity,
                   free_cash_flow, cash_conversion_ratio
            FROM vw_cashflow_quality
            WHERE symbol = %s
            ORDER BY sort_order
            """,
            [symbol],
        )
        return Response({"symbol": symbol, "profitability": profitability, "balance_sheet": balance_sheet, "cashflow": cashflow})


class HealthScoresAPI(APIView):
    @extend_schema(
        parameters=[
            OpenApiParameter("sector", OpenApiTypes.STR, OpenApiParameter.QUERY),
            OpenApiParameter("label", OpenApiTypes.STR, OpenApiParameter.QUERY),
            OpenApiParameter("limit", OpenApiTypes.INT, OpenApiParameter.QUERY),
        ],
        responses=HealthScoreSerializer(many=True),
    )
    def get(self, request):
        sector = request.query_params.get("sector")
        label = request.query_params.get("label")
        limit = min(int(request.query_params.get("limit", 100)), 500)
        where = []
        params: list = []
        if sector:
            where.append("sector = %s")
            params.append(sector)
        if label:
            where.append("health_label = %s")
            params.append(label.upper())
        where_sql = f"WHERE {' AND '.join(where)}" if where else ""
        params.append(limit)
        rows = fetch_all(
            f"""
            SELECT *
            FROM vw_health_scores_latest
            {where_sql}
            ORDER BY overall_score DESC NULLS LAST, symbol
            LIMIT %s
            """,
            params,
        )
        return Response(HealthScoreSerializer(rows, many=True).data)


class SectorScorecardAPI(APIView):
    @extend_schema(responses=SectorScorecardSerializer(many=True))
    def get(self, request):
        rows = fetch_all("SELECT * FROM vw_sector_scorecard ORDER BY avg_overall_score DESC NULLS LAST, sector")
        return Response(SectorScorecardSerializer(rows, many=True).data)


def home_page(request):
    featured = fetch_all("SELECT * FROM vw_company_financial_summary ORDER BY overall_score DESC NULLS LAST, symbol LIMIT 6")
    sectors = fetch_all("SELECT * FROM vw_sector_scorecard ORDER BY avg_overall_score DESC NULLS LAST, sector")
    insights = fetch_all(
        """
        SELECT c.company_name, p.symbol, p.is_pro, p.text
        FROM fact_pros_cons p
        JOIN dim_company c ON c.symbol = p.symbol
        ORDER BY p.generated_at DESC NULLS LAST, p.symbol
        LIMIT 8
        """
    )
    return render(request, "api/home.html", {"featured": featured, "sectors": sectors, "insights": insights})


def companies_page(request):
    companies = fetch_all("SELECT * FROM vw_company_financial_summary ORDER BY overall_score DESC NULLS LAST, symbol")
    sectors = fetch_all("SELECT DISTINCT sector FROM dim_company ORDER BY sector")
    return render(request, "api/companies.html", {"companies": companies, "sectors": sectors})


def company_detail_page(request, symbol: str):
    symbol = symbol.upper()
    company = fetch_one("SELECT * FROM vw_company_financial_summary WHERE symbol = %s", [symbol])
    if not company:
        return render(request, "api/not_found.html", {"symbol": symbol}, status=404)
    pros_cons = fetch_all("SELECT * FROM fact_pros_cons WHERE symbol = %s ORDER BY is_pro DESC, category, text", [symbol])
    documents = fetch_all(
        """
        SELECT y.year_label, y.fiscal_year, d.annual_report_url
        FROM fact_documents d
        JOIN dim_year y ON y.year_id = d.year_id
        WHERE d.symbol = %s
        ORDER BY y.sort_order DESC
        """,
        [symbol],
    )
    return render(request, "api/company_detail.html", {"company": company, "pros_cons": pros_cons, "documents": documents})


def sector_detail_page(request, name: str):
    sector = name.replace("-", " ")
    companies = fetch_all(
        "SELECT * FROM vw_company_financial_summary WHERE LOWER(sector) = LOWER(%s) ORDER BY overall_score DESC NULLS LAST, symbol",
        [sector],
    )
    scorecard = fetch_one("SELECT * FROM vw_sector_scorecard WHERE LOWER(sector) = LOWER(%s)", [sector])
    return render(request, "api/sector_detail.html", {"sector": sector, "scorecard": scorecard, "companies": companies})
