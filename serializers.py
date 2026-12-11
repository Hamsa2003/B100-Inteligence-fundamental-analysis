from rest_framework import serializers


class CompanySummarySerializer(serializers.Serializer):
    symbol = serializers.CharField()
    company_name = serializers.CharField(allow_null=True)
    sector = serializers.CharField(allow_null=True)
    sub_sector = serializers.CharField(allow_null=True, required=False)
    latest_year = serializers.CharField(allow_null=True, required=False)
    sales = serializers.DecimalField(max_digits=20, decimal_places=4, allow_null=True, required=False)
    operating_profit = serializers.DecimalField(max_digits=20, decimal_places=4, allow_null=True, required=False)
    opm_pct = serializers.DecimalField(max_digits=12, decimal_places=4, allow_null=True, required=False)
    net_profit = serializers.DecimalField(max_digits=20, decimal_places=4, allow_null=True, required=False)
    debt_to_equity = serializers.DecimalField(max_digits=20, decimal_places=6, allow_null=True, required=False)
    free_cash_flow = serializers.DecimalField(max_digits=20, decimal_places=4, allow_null=True, required=False)
    overall_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True, required=False)
    health_label = serializers.CharField(allow_null=True, required=False)


class HealthScoreSerializer(serializers.Serializer):
    symbol = serializers.CharField()
    company_name = serializers.CharField(allow_null=True)
    sector = serializers.CharField(allow_null=True)
    computed_at = serializers.DateTimeField()
    overall_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    profitability_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    growth_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    leverage_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    cashflow_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    dividend_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    trend_score = serializers.DecimalField(max_digits=8, decimal_places=4, allow_null=True)
    health_label = serializers.CharField(allow_null=True)


class SectorScorecardSerializer(serializers.Serializer):
    sector = serializers.CharField()
    company_count = serializers.IntegerField()
    avg_overall_score = serializers.DecimalField(max_digits=20, decimal_places=6, allow_null=True)
    avg_profitability_score = serializers.DecimalField(max_digits=20, decimal_places=6, allow_null=True)
    avg_growth_score = serializers.DecimalField(max_digits=20, decimal_places=6, allow_null=True)
    avg_leverage_score = serializers.DecimalField(max_digits=20, decimal_places=6, allow_null=True)
    avg_cashflow_score = serializers.DecimalField(max_digits=20, decimal_places=6, allow_null=True)
    strong_company_count = serializers.IntegerField()
    weak_company_count = serializers.IntegerField()
