"""Generate module skeletons that later lanes fill in."""

import pathlib

MODULES = {
    "customers": "Customer records, contacts and credit accounts.",
    "products": "Product catalogue and categories.",
    "services_catalogue": "Priced services (photocopy, printing, scanning, design).",
    "suppliers": "Supplier records and contacts.",
    "inventory": "Stock locations, balances, movements, adjustments and stocktakes.",
    "sales": "Sales, sale items, receipts and refunds.",
    "payments": "Payment records and reversals.",
    "orders": "Customer orders, status history and fulfilment.",
    "printing": "Printing jobs, specifications, quotations and production records.",
    "procurement": "Purchase requests, purchase orders and goods receipts.",
    "finance": "Chart of accounts, journals, expenses, receivables and payables.",
    "administration": "Tasks and checklists.",
    "notifications": "Operational notifications.",
    "documents": "File references and business documents.",
    "reporting": "Read-only reporting and dashboard aggregates.",
    "audit": "Immutable business audit events.",
    "configuration": "Business, POS, printing and user configuration.",
}

root = pathlib.Path(__file__).parent.parent / "apps" / "backend" / "modules"

for name, description in MODULES.items():
    module_dir = root / name
    module_dir.mkdir(parents=True, exist_ok=True)
    (module_dir / "__init__.py").write_text(
        f'"""Doku {name} module. {description}"""\n', encoding="utf-8", newline="\n"
    )
    (module_dir / "apps.py").write_text(
        "from django.apps import AppConfig\n\n\n"
        f"class {name.title().replace('_', '')}Config(AppConfig):\n"
        f'    name = "modules.{name}"\n'
        f'    label = "{name}"\n'
        f'    verbose_name = "{description.rstrip(".")}"\n'
        '    default_auto_field = "django.db.models.BigAutoField"\n',
        encoding="utf-8",
        newline="\n",
    )
    (module_dir / "models.py").write_text(
        f'"""Models for the {name} module."""\n', encoding="utf-8", newline="\n"
    )
    (module_dir / "urls.py").write_text(
        f'"""URL routes for the {name} module."""\n\nurlpatterns = []\n',
        encoding="utf-8",
        newline="\n",
    )

print("created", len(MODULES), "module skeletons")
