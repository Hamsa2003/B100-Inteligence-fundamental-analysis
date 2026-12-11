from django.urls import path

from .views import (
    ApiRoot,
    CompanyCashflowAPI,
    CompanyChartsAPI,
    CompanyProfitabilityAPI,
    CompanySummaryDetailAPI,
    CompanySummaryListAPI,
    HealthScoresAPI,
    SectorScorecardAPI,
)


urlpatterns = [
    path("", ApiRoot.as_view(), name="api-root"),
    path("companies/", CompanySummaryListAPI.as_view(), name="company-list"),
    path("companies/<str:symbol>/", CompanySummaryDetailAPI.as_view(), name="company-detail"),
    path("companies/<str:symbol>/profitability/", CompanyProfitabilityAPI.as_view(), name="company-profitability"),
    path("companies/<str:symbol>/cashflow/", CompanyCashflowAPI.as_view(), name="company-cashflow"),
    path("companies/<str:symbol>/charts/", CompanyChartsAPI.as_view(), name="company-charts"),
    path("health-scores/", HealthScoresAPI.as_view(), name="health-scores"),
    path("sectors/", SectorScorecardAPI.as_view(), name="sector-scorecard"),
]
