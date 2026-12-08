"""Read-only smoke tests against the real Nexus API.

They run only when ``NEXUS_LIVE_TESTS=1``. Each network runs only when its key
is set: ``NEXUS_API_KEY`` (mainnet), ``NEXUS_API_KEY_PREPROD`` and
``NEXUS_API_KEY_PREVIEW``. ``pytest`` stays offline by default. Keys come from
1Password::

    just live-test

They only read: they never submit a transaction.
"""

import os
from typing import TypeVar

import httpx2
import pytest

from gerowallet_nexus_client import AuthenticatedClient
from gerowallet_nexus_client.api.cardano_addresses import get_utxos_by_address
from gerowallet_nexus_client.api.cardano_blocks import get_block_information, get_latest_block
from gerowallet_nexus_client.api.cardano_epochs import get_latest_epoch, get_latest_epoch_parameters
from gerowallet_nexus_client.api.cardano_network import get_era_summaries, get_network_info, get_system_start
from gerowallet_nexus_client.models import ErrorResponse, GetLatestBlockNetwork

BASE_URL = "https://nexus.gerowallet.io"

KEY_VARIABLES = {
    "mainnet": "NEXUS_API_KEY",
    "preprod": "NEXUS_API_KEY_PREPROD",
    "preview": "NEXUS_API_KEY_PREVIEW",
}

LIVE = os.environ.get("NEXUS_LIVE_TESTS") == "1"

# Wallets that hold test ada, so their UTxO lists are not empty.
FUNDED = {
    "preprod": "addr_test1qz4jqy2zxzrv0w9st6dswdeknplytqrntffsklk87uuky08xx93gprv20sax56t0hmgj5my04kl5cajtggctfx707gyq02rsyx",
    "preview": "addr_test1qr8frtqv805mpvnpq0pqunpk4jqgapp5rp9slj899n7tkwvvf509ychrk8j0tjsazxgpmq8ytaz63nyt7qjlp3mrcn3sk7a5tm",
}

MIN_BLOCK = {"mainnet": 13_000_000, "preprod": 4_000_000, "preview": 3_000_000}

T = TypeVar("T")


def key(network: str) -> str:
    return os.environ.get(KEY_VARIABLES[network], "")


NETWORKS = [
    pytest.param(
        network,
        marks=pytest.mark.skipif(
            not (LIVE and key(network)),
            reason=f"set NEXUS_LIVE_TESTS=1 and {KEY_VARIABLES[network]} (just live-test)",
        ),
    )
    for network in KEY_VARIABLES
]


def client(network: str, api_key: str | None = None) -> AuthenticatedClient:
    return AuthenticatedClient(
        base_url=BASE_URL,
        token=key(network) if api_key is None else api_key,
        auth_header_name="X-Api-Key",
        prefix="",
        raise_on_unexpected_status=False,
        timeout=httpx2.Timeout(60),
    )


def ok(body: T | ErrorResponse | None) -> T:
    """Fails on an error body or no body, and returns the decoded success body."""
    assert body is not None
    assert not isinstance(body, ErrorResponse), body
    return body


@pytest.mark.parametrize("network", NETWORKS)
class TestEveryNetwork:
    def test_latest_block(self, network: str) -> None:
        with client(network) as api:
            block = ok(get_latest_block.sync(client=api))
            assert isinstance(block.hash_, str)
            assert len(block.hash_) == 64
            assert isinstance(block.height, int)
            assert block.height > MIN_BLOCK[network]
            ok(get_block_information.sync(block.hash_, client=api))

    def test_explicit_network(self, network: str) -> None:
        with client(network) as api:
            ok(get_latest_block.sync(client=api, network=GetLatestBlockNetwork(f"CARDANO_{network.upper()}")))

    def test_network_epoch_and_parameters(self, network: str) -> None:
        with client(network) as api:
            for call in (
                get_network_info,
                get_system_start,
                get_era_summaries,
                get_latest_epoch,
                get_latest_epoch_parameters,
            ):
                ok(call.sync(client=api))

    def test_address_utxos(self, network: str) -> None:
        if network not in FUNDED:
            pytest.skip("no funded wallet on this network")
        with client(network) as api:
            utxos = ok(get_utxos_by_address.sync(FUNDED[network], client=api, page_size=10))
        assert utxos, f"no UTxOs at {FUNDED[network]}"
        assert all(utxo.address == FUNDED[network] for utxo in utxos)

    def test_network_mismatch(self, network: str) -> None:
        other = "CARDANO_PREPROD" if network == "mainnet" else "CARDANO_MAINNET"
        with client(network) as api:
            response = get_latest_block.sync_detailed(client=api, network=GetLatestBlockNetwork(other))
        assert response.status_code == 400

    def test_bad_key(self, network: str) -> None:
        with client(network, "nxs_not_a_real_key") as api:
            response = get_latest_block.sync_detailed(client=api)
        assert response.status_code == 401
