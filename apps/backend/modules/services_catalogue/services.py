"""Write-side operations for the services catalogue.

The authoritative implementation lives in ``modules.products.services`` so
product categories and services share one catalogue. These thin delegations
keep the services namespace stable for its API consumers.
"""


def create_service(*, business, service_code, name, category=None, **fields):
    from modules.products.services import create_service as create_catalogue_service

    return create_catalogue_service(
        business=business,
        service_code=service_code,
        name=name,
        category=category,
        **fields,
    )


def update_service(service, **fields):
    from modules.products.services import update_service as update_catalogue_service

    return update_catalogue_service(service, **fields)
