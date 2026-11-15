"""Read-side queries for the services catalogue.

The catalogue itself is owned by ``modules.products``; this namespace exposes
the service-facing reads so the services API surface stays independent of the
product API surface.
"""


def list_services(business_id, *, search=None, status=None):
    from modules.products.selectors import list_services as list_products_services

    return list_products_services(business_id, search=search, status=status)


def get_service(business_id, service_id):
    from modules.products.selectors import get_service as get_product_service

    return get_product_service(business_id, service_id)
