"""Model surface for the services catalogue.

The ``Service`` entity is owned by the products catalogue app
(``modules.products.models``) so products, categories and services share one
catalogue schema and migration history. It is re-exported here so consumers can
address the services namespace without knowing that detail.
"""

from modules.products.models import Service

__all__ = ["Service"]
