from django.contrib import admin

from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("symbol", "company_name", "sector", "sub_sector")
    search_fields = ("symbol", "company_name", "sector")
    list_filter = ("sector",)
