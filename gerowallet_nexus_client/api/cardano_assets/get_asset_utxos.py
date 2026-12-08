from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_utxo_dto import AddressUtxoDto
from ...models.error_response import ErrorResponse
from ...models.get_asset_utxos_network import GetAssetUtxosNetwork
from ...models.get_asset_utxos_order import GetAssetUtxosOrder
from ...types import UNSET, Response, Unset


def _get_kwargs(
    unit: str,
    *,
    network: GetAssetUtxosNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    order: GetAssetUtxosOrder | Unset = GetAssetUtxosOrder.DESC,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["page"] = page

    params["pageSize"] = page_size

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/assets/{unit}/utxos".format(
            unit=quote(str(unit), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[AddressUtxoDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AddressUtxoDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ErrorResponse.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[AddressUtxoDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetUtxosNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    order: GetAssetUtxosOrder | Unset = GetAssetUtxosOrder.DESC,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | list[AddressUtxoDto]]:
    """Get all UTxOs holding a Cardano native asset

     Unspent UTxOs currently holding the asset, read from db-sync, with yaci-store and then the db-sync
    behind Koios as fallbacks. Sorted by slot: order=desc (default) returns newest first, order=asc
    returns oldest first (ties broken by tx hash, then output index, in the same direction). To page,
    pass the X-Next-Cursor header of a full page back as the cursor parameter (with the same order). A
    cursor resumes after the last UTxO it saw, so pages do not shift when UTxOs are created or spent
    between requests; page numbers still work but drift near the tip, and deep page numbers are slow on
    assets with a long history. The cursor is opaque; do not construct or parse one.

    Args:
        unit (str):
        network (GetAssetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        order (GetAssetUtxosOrder | Unset):  Default: GetAssetUtxosOrder.DESC.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressUtxoDto]]
    """

    kwargs = _get_kwargs(
        unit=unit,
        network=network,
        page=page,
        page_size=page_size,
        order=order,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetUtxosNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    order: GetAssetUtxosOrder | Unset = GetAssetUtxosOrder.DESC,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | list[AddressUtxoDto] | None:
    """Get all UTxOs holding a Cardano native asset

     Unspent UTxOs currently holding the asset, read from db-sync, with yaci-store and then the db-sync
    behind Koios as fallbacks. Sorted by slot: order=desc (default) returns newest first, order=asc
    returns oldest first (ties broken by tx hash, then output index, in the same direction). To page,
    pass the X-Next-Cursor header of a full page back as the cursor parameter (with the same order). A
    cursor resumes after the last UTxO it saw, so pages do not shift when UTxOs are created or spent
    between requests; page numbers still work but drift near the tip, and deep page numbers are slow on
    assets with a long history. The cursor is opaque; do not construct or parse one.

    Args:
        unit (str):
        network (GetAssetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        order (GetAssetUtxosOrder | Unset):  Default: GetAssetUtxosOrder.DESC.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressUtxoDto]
    """

    return sync_detailed(
        unit=unit,
        client=client,
        network=network,
        page=page,
        page_size=page_size,
        order=order,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetUtxosNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    order: GetAssetUtxosOrder | Unset = GetAssetUtxosOrder.DESC,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | list[AddressUtxoDto]]:
    """Get all UTxOs holding a Cardano native asset

     Unspent UTxOs currently holding the asset, read from db-sync, with yaci-store and then the db-sync
    behind Koios as fallbacks. Sorted by slot: order=desc (default) returns newest first, order=asc
    returns oldest first (ties broken by tx hash, then output index, in the same direction). To page,
    pass the X-Next-Cursor header of a full page back as the cursor parameter (with the same order). A
    cursor resumes after the last UTxO it saw, so pages do not shift when UTxOs are created or spent
    between requests; page numbers still work but drift near the tip, and deep page numbers are slow on
    assets with a long history. The cursor is opaque; do not construct or parse one.

    Args:
        unit (str):
        network (GetAssetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        order (GetAssetUtxosOrder | Unset):  Default: GetAssetUtxosOrder.DESC.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressUtxoDto]]
    """

    kwargs = _get_kwargs(
        unit=unit,
        network=network,
        page=page,
        page_size=page_size,
        order=order,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetUtxosNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    order: GetAssetUtxosOrder | Unset = GetAssetUtxosOrder.DESC,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | list[AddressUtxoDto] | None:
    """Get all UTxOs holding a Cardano native asset

     Unspent UTxOs currently holding the asset, read from db-sync, with yaci-store and then the db-sync
    behind Koios as fallbacks. Sorted by slot: order=desc (default) returns newest first, order=asc
    returns oldest first (ties broken by tx hash, then output index, in the same direction). To page,
    pass the X-Next-Cursor header of a full page back as the cursor parameter (with the same order). A
    cursor resumes after the last UTxO it saw, so pages do not shift when UTxOs are created or spent
    between requests; page numbers still work but drift near the tip, and deep page numbers are slow on
    assets with a long history. The cursor is opaque; do not construct or parse one.

    Args:
        unit (str):
        network (GetAssetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        order (GetAssetUtxosOrder | Unset):  Default: GetAssetUtxosOrder.DESC.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressUtxoDto]
    """

    return (
        await asyncio_detailed(
            unit=unit,
            client=client,
            network=network,
            page=page,
            page_size=page_size,
            order=order,
            cursor=cursor,
        )
    ).parsed
