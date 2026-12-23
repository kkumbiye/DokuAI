"""Web views for products, services, customers and suppliers."""

from decimal import Decimal

from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse
from django.views.decorators.http import require_POST

from web.parsing import InputError, decimal_value, text
from web.workspace import error_message, permission_required, render_screen


# ---------------------------------------------------------------------------
# Products
# ---------------------------------------------------------------------------
@permission_required("products.view")
def product_list(request):
    from modules.products.selectors import list_categories, list_products

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    category_id = (request.GET.get("category") or "").strip()
    products = list_products(business.pk, search=query or None, category_id=category_id or None)
    categories = list(list_categories(business.pk))
    selected_category = next((c for c in categories if str(c.pk) == category_id), None)
    return render_screen(
        request,
        "web/products/list.html",
        "Products and Services",
        "products",
        subtitle="Manage the products and services your business sells.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services"},
        ],
        products=products,
        categories=categories,
        selected_category=selected_category,
        query=query,
    )


def _product_payload(request, business):
    from modules.products.selectors import get_category

    data = request.POST
    sku = text(data, "sku", required=True, label="a SKU")
    name = text(data, "name", required=True, label="a product name")
    category_id = (data.get("category") or "").strip()
    category = None
    if category_id:
        category = get_category(business.pk, category_id)
        if category is None:
            raise InputError("Choose a valid category.")
    payload = {
        "sku": sku,
        "name": name,
        "category": category,
        "description": text(data, "description"),
        "unit_of_measure": text(data, "unit_of_measure", default="Each"),
        "purchase_cost": decimal_value(
            data, "purchase_cost", required=False, default=Decimal("0"), minimum=0, label="purchase cost"
        ),
        "selling_price": decimal_value(data, "selling_price", label="selling price", minimum=0),
        "reorder_level": decimal_value(
            data, "reorder_level", required=False, default=Decimal("0"), minimum=0, label="reorder level"
        ),
        "track_inventory": data.get("track_inventory") == "on",
        "currency_code": business.default_currency,
    }
    return payload


@permission_required("products.create")
def product_new(request):
    from modules.products.selectors import list_categories
    from modules.products.services import create_product

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            payload = _product_payload(request, business)
            product = create_product(business=business, **payload)
            messages.success(request, f"Product {product.sku} was created.")
            return redirect("web:product_detail", pk=product.pk)
        except Exception as exc:  # noqa: BLE001 - present the backend message
            error = error_message(exc)
    return render_screen(
        request,
        "web/products/form.html",
        "Add product",
        "products",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Add product"},
        ],
        product=None,
        categories=list_categories(business.pk),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("products.view")
def product_detail(request, pk):
    from modules.inventory.selectors import stock_balances_for
    from modules.products.selectors import get_product

    business = request.workspace.business
    product = get_product(business.pk, pk)
    if product is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Product not found",
            "products",
            http_status=404,
            back_url=reverse("web:products"),
        )
    return render_screen(
        request,
        "web/products/detail.html",
        product.name,
        "products",
        subtitle=f"Product {product.sku}",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": product.name},
        ],
        product=product,
        balances=stock_balances_for(business, product=product),
    )


@permission_required("products.update")
def product_edit(request, pk):
    from modules.products.selectors import get_product, list_categories
    from modules.products.services import update_product

    business = request.workspace.business
    product = get_product(business.pk, pk)
    if product is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Product not found",
            "products",
            http_status=404,
            back_url=reverse("web:products"),
        )
    error = ""
    if request.method == "POST":
        try:
            payload = _product_payload(request, business)
            payload.pop("currency_code", None)
            update_product(product, **payload)
            messages.success(request, f"Product {product.sku} was updated.")
            return redirect("web:product_detail", pk=product.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/products/form.html",
        "Edit product",
        "products",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": product.name, "url": reverse("web:product_detail", args=[product.pk])},
            {"label": "Edit"},
        ],
        product=product,
        categories=list_categories(business.pk),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@require_POST
@permission_required("products.create")
def product_toggle(request, pk):
    from modules.products.selectors import get_product
    from modules.products.services import update_product

    business = request.workspace.business
    try:
        product = get_product(business.pk, pk)
        if product is None:
            raise InputError("The product could not be found.")
        new_status = "inactive" if product.status == "active" else "active"
        update_product(product, status=new_status)
        messages.success(request, f"{product.name} is now {new_status.lower()}.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:product_detail", pk=pk)


# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
@permission_required("services.view")
def service_list(request):
    from modules.services_catalogue.selectors import list_services

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    services = list_services(business.pk, search=query or None)
    return render_screen(
        request,
        "web/services/list.html",
        "Services",
        "products",
        subtitle="Standard services the business offers.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Services"},
        ],
        services=services,
        query=query,
    )


def _service_payload(request, business):
    data = request.POST
    return {
        "service_code": text(data, "service_code", required=True, label="a service code"),
        "name": text(data, "name", required=True, label="a service name"),
        "description": text(data, "description"),
        "standard_price": decimal_value(data, "standard_price", label="standard price", minimum=0),
        "currency_code": business.default_currency,
    }


@permission_required("services.create")
def service_new(request):
    from modules.services_catalogue.services import create_service

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            service = create_service(business=business, **_service_payload(request, business))
            messages.success(request, f"Service {service.service_code} was created.")
            return redirect("web:services")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/services/form.html",
        "Add service",
        "products",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Services", "url": reverse("web:services")},
            {"label": "Add service"},
        ],
        service=None,
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("services.update")
def service_edit(request, pk):
    from modules.services_catalogue.selectors import get_service
    from modules.services_catalogue.services import update_service

    business = request.workspace.business
    service = get_service(business.pk, pk)
    if service is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Service not found",
            "products",
            http_status=404,
            back_url=reverse("web:services"),
        )
    error = ""
    if request.method == "POST":
        try:
            payload = _service_payload(request, business)
            payload.pop("currency_code", None)
            update_service(service, **payload)
            messages.success(request, f"Service {service.service_code} was updated.")
            return redirect("web:services")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/services/form.html",
        "Edit service",
        "products",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Services", "url": reverse("web:services")},
            {"label": service.name},
        ],
        service=service,
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


# ---------------------------------------------------------------------------
# Customers
# ---------------------------------------------------------------------------
@permission_required("customers.view")
def customer_list(request):
    from modules.customers.selectors import list_customers

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    customers = list_customers(business.pk, search=query or None)
    return render_screen(
        request,
        "web/customers/list.html",
        "Customers",
        "customers",
        subtitle="Customer records, contact details and account balances.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Customers"}],
        customers=customers,
        query=query,
    )


def _customer_payload(request):
    data = request.POST
    customer_type = text(data, "customer_type", default="Individual")
    if customer_type not in {"Individual", "Organisation"}:
        raise InputError("Choose Individual or Organisation.")
    first_name = text(data, "first_name")
    last_name = text(data, "last_name")
    organisation_name = text(data, "organisation_name")
    if customer_type == "Individual" and not (first_name or last_name):
        raise InputError("Enter the customer's first or last name.")
    if customer_type == "Organisation" and not organisation_name:
        raise InputError("Enter the organisation name.")
    return {
        "customer_type": customer_type,
        "first_name": first_name,
        "last_name": last_name,
        "organisation_name": organisation_name,
        "phone_number": text(data, "phone_number"),
        "email": text(data, "email"),
        "address": text(data, "address"),
        "notes": text(data, "notes"),
        "credit_enabled": data.get("credit_enabled") == "on",
    }


@permission_required("customers.create")
def customer_new(request):
    from modules.customers.services import create_customer, ensure_account

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            payload = _customer_payload(request)
            customer = create_customer(business=business, **payload)
            if payload["credit_enabled"]:
                ensure_account(business=business, customer=customer, currency_code=business.default_currency)
            messages.success(request, f"{customer.display_name} was added.")
            return redirect("web:customer_detail", pk=customer.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/customers/form.html",
        "Add customer",
        "customers",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Customers", "url": reverse("web:customers")},
            {"label": "Add customer"},
        ],
        customer=None,
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("customers.view")
def customer_detail(request, pk):
    from modules.customers.selectors import (
        account_for_customer,
        get_customer,
        list_account_transactions,
        list_contacts,
    )
    from modules.sales.selectors import sales_for

    business = request.workspace.business
    customer = get_customer(business.pk, pk)
    if customer is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Customer not found",
            "customers",
            http_status=404,
            back_url=reverse("web:customers"),
        )
    try:
        account = account_for_customer(business.pk, pk)
    except Exception:  # noqa: BLE001 - a customer may not have an account yet
        account = None
    transactions = list_account_transactions(business.pk, pk) if account else []
    return render_screen(
        request,
        "web/customers/detail.html",
        customer.display_name,
        "customers",
        subtitle="Customer profile and account",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Customers", "url": reverse("web:customers")},
            {"label": customer.display_name},
        ],
        customer=customer,
        account=account,
        transactions=transactions,
        contacts=list_contacts(business.pk, pk),
        sales=sales_for(business, customer=customer)[:10],
    )


@permission_required("customers.update")
def customer_edit(request, pk):
    from modules.customers.selectors import get_customer
    from modules.customers.services import update_customer

    business = request.workspace.business
    customer = get_customer(business.pk, pk)
    if customer is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Customer not found",
            "customers",
            http_status=404,
            back_url=reverse("web:customers"),
        )
    error = ""
    if request.method == "POST":
        try:
            update_customer(customer, **_customer_payload(request))
            messages.success(request, f"{customer.display_name} was updated.")
            return redirect("web:customer_detail", pk=customer.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/customers/form.html",
        "Edit customer",
        "customers",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Customers", "url": reverse("web:customers")},
            {"label": customer.display_name, "url": reverse("web:customer_detail", args=[customer.pk])},
            {"label": "Edit"},
        ],
        customer=customer,
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@require_POST
@permission_required("payments.create")
def customer_payment(request, pk):
    from modules.customers.selectors import get_customer
    from modules.payments.services import record_customer_payment

    business = request.workspace.business
    try:
        customer = get_customer(business.pk, pk)
        if customer is None:
            raise InputError("The customer could not be found.")
        amount = decimal_value(request.POST, "amount", label="payment amount", minimum=0, allow_zero=False)
        method = text(request.POST, "payment_method", default="Cash")
        if method not in {"Cash", "Bank Transfer", "EFTPOS", "Digital"}:
            raise InputError("Choose a valid payment method.")
        payment = record_customer_payment(
            business=business,
            customer=customer,
            payment_method=method,
            amount=amount,
            received_by=request.user,
            external_reference=text(request.POST, "external_reference"),
        )
        messages.success(
            request,
            f"Payment {payment.payment_number} of {business.default_currency} {amount:,.2f} was recorded.",
        )
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:customer_detail", pk=pk)


# ---------------------------------------------------------------------------
# Suppliers
# ---------------------------------------------------------------------------
@permission_required("suppliers.view")
def supplier_list(request):
    from modules.suppliers.selectors import list_suppliers

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    return render_screen(
        request,
        "web/suppliers/list.html",
        "Suppliers",
        "suppliers",
        subtitle="Supplier records and contact details.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Suppliers"}],
        suppliers=list_suppliers(business.pk, search=query or None),
        query=query,
    )


def _supplier_payload(request):
    data = request.POST
    return {
        "name": text(data, "name", required=True, label="a supplier name"),
        "contact_person": text(data, "contact_person"),
        "phone_number": text(data, "phone_number"),
        "email": text(data, "email"),
        "address": text(data, "address"),
        "payment_terms": text(data, "payment_terms"),
        "notes": text(data, "notes"),
    }


@permission_required("suppliers.create")
def supplier_new(request):
    from modules.suppliers.services import create_supplier

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            supplier = create_supplier(business=business, **_supplier_payload(request))
            messages.success(request, f"{supplier.name} was added.")
            return redirect("web:supplier_detail", pk=supplier.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/suppliers/form.html",
        "Add supplier",
        "suppliers",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Suppliers", "url": reverse("web:suppliers")},
            {"label": "Add supplier"},
        ],
        supplier=None,
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("suppliers.view")
def supplier_detail(request, pk):
    from modules.suppliers.selectors import (
        get_supplier,
        list_contacts,
        supplier_purchase_orders,
        supplier_transactions,
    )

    business = request.workspace.business
    supplier = get_supplier(business.pk, pk)
    if supplier is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Supplier not found",
            "suppliers",
            http_status=404,
            back_url=reverse("web:suppliers"),
        )
    return render_screen(
        request,
        "web/suppliers/detail.html",
        supplier.name,
        "suppliers",
        subtitle="Supplier profile and purchasing history",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Suppliers", "url": reverse("web:suppliers")},
            {"label": supplier.name},
        ],
        supplier=supplier,
        contacts=list_contacts(business.pk, pk),
        purchase_orders=supplier_purchase_orders(supplier),
        transactions=supplier_transactions(supplier),
    )


@permission_required("suppliers.update")
def supplier_edit(request, pk):
    from modules.suppliers.selectors import get_supplier
    from modules.suppliers.services import update_supplier

    business = request.workspace.business
    supplier = get_supplier(business.pk, pk)
    if supplier is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Supplier not found",
            "suppliers",
            http_status=404,
            back_url=reverse("web:suppliers"),
        )
    error = ""
    if request.method == "POST":
        try:
            update_supplier(supplier, **_supplier_payload(request))
            messages.success(request, f"{supplier.name} was updated.")
            return redirect("web:supplier_detail", pk=supplier.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/suppliers/form.html",
        "Edit supplier",
        "suppliers",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Suppliers", "url": reverse("web:suppliers")},
            {"label": supplier.name, "url": reverse("web:supplier_detail", args=[supplier.pk])},
            {"label": "Edit"},
        ],
        supplier=supplier,
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


# ---------------------------------------------------------------------------
# Product categories
# ---------------------------------------------------------------------------
@permission_required("products.view")
def categories(request):
    from modules.products.selectors import list_categories

    business = request.workspace.business
    return render_screen(
        request,
        "web/products/categories.html",
        "Product categories",
        "products",
        subtitle="Group products and services for filtering and reporting.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Categories"},
        ],
        categories=list(list_categories(business.pk)),
    )


def _category_payload(request, business):
    from modules.products.selectors import get_category

    data = request.POST
    name = text(data, "name", required=True, label="a category name")
    parent_id = (data.get("parent") or "").strip()
    parent = None
    if parent_id:
        parent = get_category(business.pk, parent_id)
        if parent is None:
            raise InputError("Choose a valid parent category.")
    return {
        "name": name,
        "description": text(data, "description"),
        "parent": parent,
    }


@permission_required("products.create")
def category_new(request):
    from modules.products.selectors import list_categories
    from modules.products.services import create_category

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            payload = _category_payload(request, business)
            category = create_category(business=business, **payload)
            messages.success(request, f"Category {category.name} was created.")
            return redirect("web:categories")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/products/category_form.html",
        "New category",
        "products",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Categories", "url": reverse("web:categories")},
            {"label": "New category"},
        ],
        categories=list(list_categories(business.pk)),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("products.update")
def category_edit(request, pk):
    from modules.products.selectors import get_category, list_categories
    from modules.products.services import update_category

    business = request.workspace.business
    category = get_category(business.pk, pk)
    if category is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Category not found",
            "products",
            http_status=404,
            back_url=reverse("web:categories"),
        )
    error = ""
    if request.method == "POST":
        try:
            payload = _category_payload(request, business)
            if payload["parent"] is not None and payload["parent"].pk == category.pk:
                raise InputError("A category cannot be its own parent.")
            update_category(category, **payload)
            messages.success(request, f"Category {category.name} was updated.")
            return redirect("web:categories")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/products/category_form.html",
        "Edit category",
        "products",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Products and Services", "url": reverse("web:products")},
            {"label": "Categories", "url": reverse("web:categories")},
            {"label": category.name},
        ],
        category=category,
        categories=[c for c in list_categories(business.pk) if c.pk != category.pk],
        form=request.POST if request.method == "POST" else {},
        error=error,
    )
