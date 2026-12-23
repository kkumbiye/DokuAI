"""CSV export builders for the financial and operational reports."""

import csv
import io


def _writer():
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    return buffer, writer


def _row(writer, *values):
    writer.writerow(["" if value is None else value for value in values])


def report_csv(report, data, *, start, end, as_of):
    """Return ``(filename, csv_text)`` for a supported report slug."""
    buffer, writer = _writer()
    if report == "profit-loss":
        _row(writer, "Profit and loss")
        _row(writer, "From", start.isoformat(), "To", end.isoformat())
        _row(writer)
        _row(writer, "Revenue")
        _row(writer, "Account code", "Account", "Amount")
        for line in data.get("revenue", []):
            _row(writer, line.get("account_code"), line.get("account_name"), line.get("amount"))
        _row(writer, "", "Total revenue", data.get("revenue_total"))
        _row(writer)
        _row(writer, "Expenses")
        _row(writer, "Account code", "Account", "Amount")
        for line in data.get("expense", []):
            _row(writer, line.get("account_code"), line.get("account_name"), line.get("amount"))
        _row(writer, "", "Total expenses", data.get("expense_total"))
        _row(writer)
        _row(writer, "", "Net profit", data.get("net_profit"))
        filename = f"doku-profit-loss-{start:%Y%m%d}-{end:%Y%m%d}.csv"
    elif report == "trial-balance":
        _row(writer, "Trial balance")
        _row(writer, "From", start.isoformat(), "To", end.isoformat())
        _row(writer, "Code", "Account", "Type", "Debit", "Credit", "Balance")
        for line in data.get("lines", []):
            _row(
                writer,
                line.get("account_code"),
                line.get("account_name"),
                line.get("account_type"),
                line.get("debit"),
                line.get("credit"),
                line.get("balance"),
            )
        _row(writer, "", "", "Totals", data.get("total_debit"), data.get("total_credit"), "")
        filename = f"doku-trial-balance-{start:%Y%m%d}-{end:%Y%m%d}.csv"
    elif report == "balance-sheet":
        _row(writer, "Balance sheet")
        _row(writer, "As at", as_of.isoformat())
        for section, key in (("Assets", "assets"), ("Liabilities", "liabilities"), ("Equity", "equity")):
            _row(writer)
            _row(writer, section)
            _row(writer, "Account code", "Account", "Balance")
            for line in data.get(key, []):
                _row(writer, line.get("account_code"), line.get("account_name"), line.get("balance"))
        _row(writer)
        _row(writer, "Total assets", data.get("total_assets"))
        _row(writer, "Total liabilities", data.get("total_liabilities"))
        _row(writer, "Total equity", data.get("total_equity"))
        _row(writer, "Liabilities and equity", data.get("total_liabilities_and_equity"))
        filename = f"doku-balance-sheet-{as_of:%Y%m%d}.csv"
    elif report == "cash-summary":
        _row(writer, "Cash summary")
        _row(writer, "From", start.isoformat(), "To", end.isoformat())
        _row(writer, "Account", "Opening", "Receipts", "Payments", "Net change", "Closing")
        for account in data.get("accounts", []):
            _row(
                writer,
                f"{account.get('account_code')} {account.get('account_name')}",
                account.get("opening_balance"),
                account.get("receipts"),
                account.get("payments"),
                account.get("net_change"),
                account.get("closing_balance"),
            )
        _row(
            writer,
            "Totals",
            "",
            data.get("receipts_total"),
            data.get("payments_total"),
            data.get("net_change"),
            data.get("closing_total"),
        )
        filename = f"doku-cash-summary-{start:%Y%m%d}-{end:%Y%m%d}.csv"
    elif report == "sales":
        _row(writer, "Daily sales")
        _row(writer, "From", start.isoformat(), "To", end.isoformat())
        _row(writer, "Date", "Gross", "Discounts", "Tax", "Net", "Transactions")
        for row in data.get("rows", []):
            _row(
                writer,
                row.get("date"),
                row.get("gross"),
                row.get("discounts"),
                row.get("tax"),
                row.get("net"),
                row.get("transaction_count"),
            )
        filename = f"doku-sales-{start:%Y%m%d}-{end:%Y%m%d}.csv"
    elif report == "inventory":
        _row(writer, "Inventory summary")
        _row(writer, "Units on hand", data.get("total_quantity_on_hand"))
        _row(writer, "Stock value", data.get("total_stock_value"))
        _row(writer, "Low stock products", data.get("low_stock_count"))
        _row(writer)
        _row(writer, "Stock by location")
        _row(writer, "Location", "Product", "Quantity", "Value")
        for row in data.get("by_location", []):
            _row(
                writer,
                row.get("location_name"),
                row.get("product_name"),
                row.get("quantity_on_hand"),
                row.get("stock_value"),
            )
        _row(writer)
        _row(writer, "Low stock products")
        _row(writer, "Product", "On hand", "Reorder level")
        for row in data.get("low_stock_products", []):
            _row(writer, row.get("product_name"), row.get("quantity_on_hand"), row.get("reorder_level"))
        filename = f"doku-inventory-{end:%Y%m%d}.csv"
    elif report == "printing":
        _row(writer, "Printing jobs report")
        _row(writer, "From", start.isoformat(), "To", end.isoformat())
        _row(writer, "Total jobs", data.get("total_jobs"))
        _row(writer, "Completed in period", data.get("jobs_completed_in_range"))
        _row(writer, "Average turnaround (hours)", data.get("average_turnaround_hours"))
        _row(writer)
        _row(writer, "Jobs by status")
        for key, value in (data.get("by_status") or {}).items():
            _row(writer, key, value)
        _row(writer)
        _row(writer, "Jobs by priority")
        for key, value in (data.get("by_priority") or {}).items():
            _row(writer, key, value)
        filename = f"doku-printing-{start:%Y%m%d}-{end:%Y%m%d}.csv"
    else:
        raise ValueError(f"Unsupported report: {report}")
    return filename, buffer.getvalue()
