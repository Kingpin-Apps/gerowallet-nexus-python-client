"""The generated client against a stand-in server (httpx2.MockTransport)."""

import importlib
import importlib.metadata
import io
import pkgutil

import httpx2
import pytest

import gerowallet_nexus_client
from gerowallet_nexus_client import AuthenticatedClient, Client
from gerowallet_nexus_client.api.cardano_epochs import get_latest_epoch
from gerowallet_nexus_client.api.cardano_transactions import submit_transaction
from gerowallet_nexus_client.errors import UnexpectedStatus
from gerowallet_nexus_client.models.epoch_dto import EpochDto
from gerowallet_nexus_client.models.get_latest_epoch_network import GetLatestEpochNetwork
from gerowallet_nexus_client.models.submit_transaction_network import SubmitTransactionNetwork
from gerowallet_nexus_client.types import File

BASE_URL = "https://nexus.gerowallet.io"

MODULES = sorted(m.name for m in pkgutil.walk_packages(gerowallet_nexus_client.__path__, "gerowallet_nexus_client."))
ENDPOINTS = [name for name in MODULES if name.count(".") == 3 and name.startswith("gerowallet_nexus_client.api.")]


class FakeNexus:
    """Answers each request from ``responses``, by path, and records it."""

    def __init__(self) -> None:
        self.requests: list[httpx2.Request] = []
        self.responses: dict[str, httpx2.Response] = {
            "/api/epoch/latest": httpx2.Response(200, json={"epoch": 1100}),
            "/api/transactions/submit": httpx2.Response(200, json="ab" * 32),
        }

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return self.responses.get(request.url.path, httpx2.Response(200, json={}))

    @property
    def transport(self) -> httpx2.MockTransport:
        return httpx2.MockTransport(self)


@pytest.fixture
def server() -> FakeNexus:
    return FakeNexus()


def nexus(server: FakeNexus) -> AuthenticatedClient:
    return AuthenticatedClient(
        base_url=BASE_URL,
        token="nxs_secret",
        auth_header_name="X-Api-Key",
        prefix="",
        httpx_args={"transport": server.transport},
    )


def test_version_matches_the_package_metadata() -> None:
    assert importlib.metadata.version("gerowallet-nexus-python-client") == gerowallet_nexus_client.__version__


@pytest.mark.parametrize("name", MODULES)
def test_every_module_imports(name: str) -> None:
    importlib.import_module(name)


@pytest.mark.parametrize("name", ENDPOINTS)
def test_every_endpoint_has_sync_and_async_calls(name: str) -> None:
    """Routes with no typed response body have only the ``_detailed`` calls."""
    module = importlib.import_module(name)
    for function in ("sync_detailed", "asyncio_detailed"):
        assert callable(getattr(module, function)), f"{name}.{function}"
    assert hasattr(module, "sync") == hasattr(module, "asyncio"), name


def test_sync_call_sends_the_network_and_key(server: FakeNexus) -> None:
    epoch = get_latest_epoch.sync(client=nexus(server), network=GetLatestEpochNetwork.CARDANO_PREPROD)

    assert isinstance(epoch, EpochDto)
    request = server.requests[0]
    assert str(request.url) == f"{BASE_URL}/api/epoch/latest?network=CARDANO_PREPROD"
    assert request.headers["x-api-key"] == "nxs_secret"
    assert "authorization" not in request.headers


async def test_async_call(server: FakeNexus) -> None:
    epoch = await get_latest_epoch.asyncio(client=nexus(server))

    assert isinstance(epoch, EpochDto)


def test_submit_sends_raw_cbor(server: FakeNexus) -> None:
    cbor = bytes.fromhex("84a400")

    tx_hash = submit_transaction.sync(
        client=nexus(server), body=File(payload=io.BytesIO(cbor)), network=SubmitTransactionNetwork.CARDANO_PREVIEW
    )

    assert tx_hash == "ab" * 32
    request = server.requests[0]
    assert request.headers["content-type"] == "application/cbor"
    assert request.content == cbor


def test_submit_sends_hex_as_json(server: FakeNexus) -> None:
    submit_transaction.sync(client=nexus(server), body="84a400")

    request = server.requests[0]
    assert request.headers["content-type"] == "application/json"
    assert request.content == b'"84a400"'


def test_unexpected_status_raises_when_asked(server: FakeNexus) -> None:
    server.responses["/api/epoch/latest"] = httpx2.Response(418, text="teapot")
    client = Client(base_url=BASE_URL, raise_on_unexpected_status=True, httpx_args={"transport": server.transport})

    with pytest.raises(UnexpectedStatus) as error:
        get_latest_epoch.sync(client=client)

    assert error.value.status_code == 418
