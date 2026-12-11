"""A client library for accessing the Nexus API."""

from .client import AuthenticatedClient, Client

__version__ = "0.1.2"

__all__ = (
    "AuthenticatedClient",
    "Client",
    "__version__",
)
