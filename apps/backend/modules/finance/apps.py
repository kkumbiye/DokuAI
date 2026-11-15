from django.apps import AppConfig


class FinanceConfig(AppConfig):
    name = "modules.finance"
    label = "finance"
    verbose_name = "Chart of accounts, journals, expenses, receivables and payables"
    default_auto_field = "django.db.models.BigAutoField"
