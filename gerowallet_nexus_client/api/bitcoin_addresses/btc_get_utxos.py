from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.btc_get_utxos_network import BtcGetUtxosNetwork
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: BtcGetUtxosNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/addresses/{address}/utxos".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorResponse | None:
    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosNetwork | Unset = UNSET,
) -> Response[ErrorResponse]:
    """Get unspent outputs for address

     The address's full unspent-output set, served by electrs as a bare array.

    GUARANTEE (mempool): unconfirmed outputs are included, with status.confirmed=false. Filter client-
    side on that flag.

    Height bounds, cursor paging and ordinals enrichment live on /utxos/page. from, to, cursor, limit
    and includeOrdinals are rejected here with 400 rather than ignored, so a client still sending them
    is told where they went instead of silently receiving this unpaged array.

    Args:
        address (str):
        network (BtcGetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosNetwork | Unset = UNSET,
) -> ErrorResponse | None:
    """Get unspent outputs for address

     The address's full unspent-output set, served by electrs as a bare array.

    GUARANTEE (mempool): unconfirmed outputs are included, with status.confirmed=false. Filter client-
    side on that flag.

    Height bounds, cursor paging and ordinals enrichment live on /utxos/page. from, to, cursor, limit
    and includeOrdinals are rejected here with 400 rather than ignored, so a client still sending them
    is told where they went instead of silently receiving this unpaged array.

    Args:
        address (str):
        network (BtcGetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosNetwork | Unset = UNSET,
) -> Response[ErrorResponse]:
    """Get unspent outputs for address

     The address's full unspent-output set, served by electrs as a bare array.

    GUARANTEE (mempool): unconfirmed outputs are included, with status.confirmed=false. Filter client-
    side on that flag.

    Height bounds, cursor paging and ordinals enrichment live on /utxos/page. from, to, cursor, limit
    and includeOrdinals are rejected here with 400 rather than ignored, so a client still sending them
    is told where they went instead of silently receiving this unpaged array.

    Args:
        address (str):
        network (BtcGetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosNetwork | Unset = UNSET,
) -> ErrorResponse | None:
    """Get unspent outputs for address

     The address's full unspent-output set, served by electrs as a bare array.

    GUARANTEE (mempool): unconfirmed outputs are included, with status.confirmed=false. Filter client-
    side on that flag.

    Height bounds, cursor paging and ordinals enrichment live on /utxos/page. from, to, cursor, limit
    and includeOrdinals are rejected here with 400 rather than ignored, so a client still sending them
    is told where they went instead of silently receiving this unpaged array.

    Args:
        address (str):
        network (BtcGetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
        )
    ).parsed
