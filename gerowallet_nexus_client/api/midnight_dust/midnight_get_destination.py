from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dust_destination_status_dto import DustDestinationStatusDto
from ...types import UNSET, Response


def _get_kwargs(
    network: str,
    *,
    dust_address: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["dustAddress"] = dust_address

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/dust/destination".format(
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DustDestinationStatusDto | None:
    if response.status_code == 200:
        response_200 = DustDestinationStatusDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DustDestinationStatusDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    dust_address: str,
) -> Response[DustDestinationStatusDto]:
    """Get DUST status for a DUST address

     DUST registration status and generation totals for one DUST address (bech32m, mn_dust...). The
    totals are per destination and counted once, however many stakes are registered to it: the indexer
    reports the same destination total against each of them, so a client that adds per-stake figures
    over-counts. Lists every stake registered to the address with its state (active, relaying,
    duplicated), including stakes registered from Cardano wallets the caller has never imported. An
    invalid address, or one for another network, is a 400. based_on_block_height and based_on_block_time
    (ISO-8601 UTC) are the last tip read from the Midnight indexer the figures come from, null until one
    has been read. settled is true when that block is at most 30 seconds old and, on an unregistered
    answer, the Cardano registration read that finds the address's stakes (cached for up to 20 seconds)
    is at most 30 seconds old too. While settled is false, treat the figures as an estimate from that
    block, and a zero or unregistered answer as possibly stale. settled does not cover Nexus's Cardano
    provider falling behind the Cardano chain.

    Args:
        network (str):
        dust_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DustDestinationStatusDto]
    """

    kwargs = _get_kwargs(
        network=network,
        dust_address=dust_address,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    dust_address: str,
) -> DustDestinationStatusDto | None:
    """Get DUST status for a DUST address

     DUST registration status and generation totals for one DUST address (bech32m, mn_dust...). The
    totals are per destination and counted once, however many stakes are registered to it: the indexer
    reports the same destination total against each of them, so a client that adds per-stake figures
    over-counts. Lists every stake registered to the address with its state (active, relaying,
    duplicated), including stakes registered from Cardano wallets the caller has never imported. An
    invalid address, or one for another network, is a 400. based_on_block_height and based_on_block_time
    (ISO-8601 UTC) are the last tip read from the Midnight indexer the figures come from, null until one
    has been read. settled is true when that block is at most 30 seconds old and, on an unregistered
    answer, the Cardano registration read that finds the address's stakes (cached for up to 20 seconds)
    is at most 30 seconds old too. While settled is false, treat the figures as an estimate from that
    block, and a zero or unregistered answer as possibly stale. settled does not cover Nexus's Cardano
    provider falling behind the Cardano chain.

    Args:
        network (str):
        dust_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DustDestinationStatusDto
    """

    return sync_detailed(
        network=network,
        client=client,
        dust_address=dust_address,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    dust_address: str,
) -> Response[DustDestinationStatusDto]:
    """Get DUST status for a DUST address

     DUST registration status and generation totals for one DUST address (bech32m, mn_dust...). The
    totals are per destination and counted once, however many stakes are registered to it: the indexer
    reports the same destination total against each of them, so a client that adds per-stake figures
    over-counts. Lists every stake registered to the address with its state (active, relaying,
    duplicated), including stakes registered from Cardano wallets the caller has never imported. An
    invalid address, or one for another network, is a 400. based_on_block_height and based_on_block_time
    (ISO-8601 UTC) are the last tip read from the Midnight indexer the figures come from, null until one
    has been read. settled is true when that block is at most 30 seconds old and, on an unregistered
    answer, the Cardano registration read that finds the address's stakes (cached for up to 20 seconds)
    is at most 30 seconds old too. While settled is false, treat the figures as an estimate from that
    block, and a zero or unregistered answer as possibly stale. settled does not cover Nexus's Cardano
    provider falling behind the Cardano chain.

    Args:
        network (str):
        dust_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DustDestinationStatusDto]
    """

    kwargs = _get_kwargs(
        network=network,
        dust_address=dust_address,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    dust_address: str,
) -> DustDestinationStatusDto | None:
    """Get DUST status for a DUST address

     DUST registration status and generation totals for one DUST address (bech32m, mn_dust...). The
    totals are per destination and counted once, however many stakes are registered to it: the indexer
    reports the same destination total against each of them, so a client that adds per-stake figures
    over-counts. Lists every stake registered to the address with its state (active, relaying,
    duplicated), including stakes registered from Cardano wallets the caller has never imported. An
    invalid address, or one for another network, is a 400. based_on_block_height and based_on_block_time
    (ISO-8601 UTC) are the last tip read from the Midnight indexer the figures come from, null until one
    has been read. settled is true when that block is at most 30 seconds old and, on an unregistered
    answer, the Cardano registration read that finds the address's stakes (cached for up to 20 seconds)
    is at most 30 seconds old too. While settled is false, treat the figures as an estimate from that
    block, and a zero or unregistered answer as possibly stale. settled does not cover Nexus's Cardano
    provider falling behind the Cardano chain.

    Args:
        network (str):
        dust_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DustDestinationStatusDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            dust_address=dust_address,
        )
    ).parsed
