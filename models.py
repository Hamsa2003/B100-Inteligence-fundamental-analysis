from django.db import models


class Company(models.Model):
    symbol = models.CharField(max_length=20, primary_key=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    sector = models.CharField(max_length=100, blank=True, null=True)
    sub_sector = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = "dim_company"

    def __str__(self) -> str:
        return self.symbol
