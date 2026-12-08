from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_holder_account_page_dto import AssetHolderAccountPageDto
from ...models.error_response import ErrorResponse
from ...models.get_asset_holder_accounts_network import GetAssetHolderAccountsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    unit: str,
    *,
    network: GetAssetHolderAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/assets/{unit}/accounts".format(
            unit=quote(str(unit), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AssetHolderAccountPageDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AssetHolderAccountPageDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AssetHolderAccountPageDto | ErrorResponse]:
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
    network: GetAssetHolderAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssetHolderAccountPageDto | ErrorResponse]:
    """List the stake accounts holding a native asset

     Holdings of the asset grouped by stake account, largest first. A wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise or script address) has no account to belong to and appears under its own payment address
    instead. Offset-paged behind an opaque cursor: the sort key is a sum over the live UTxO set, so page
    stability is best-effort and a holding that changes between page fetches can shift across a page
    boundary. Served by YACI direct SQL with no provider fallback and, unlike /holders, with no
    precomputed snapshot: a whale asset can exceed the query timeout.

    Args:
        unit (str):
        network (GetAssetHolderAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetHolderAccountPageDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        unit=unit,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetHolderAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssetHolderAccountPageDto | ErrorResponse | None:
    """List the stake accounts holding a native asset

     Holdings of the asset grouped by stake account, largest first. A wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise or script address) has no account to belong to and appears under its own payment address
    instead. Offset-paged behind an opaque cursor: the sort key is a sum over the live UTxO set, so page
    stability is best-effort and a holding that changes between page fetches can shift across a page
    boundary. Served by YACI direct SQL with no provider fallback and, unlike /holders, with no
    precomputed snapshot: a whale asset can exceed the query timeout.

    Args:
        unit (str):
        network (GetAssetHolderAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetHolderAccountPageDto | ErrorResponse
    """

    return sync_detailed(
        unit=unit,
        client=client,
        network=network,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetHolderAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssetHolderAccountPageDto | ErrorResponse]:
    """List the stake accounts holding a native asset

     Holdings of the asset grouped by stake account, largest first. A wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise or script address) has no account to belong to and appears under its own payment address
    instead. Offset-paged behind an opaque cursor: the sort key is a sum over the live UTxO set, so page
    stability is best-effort and a holding that changes between page fetches can shift across a page
    boundary. Served by YACI direct SQL with no provider fallback and, unlike /holders, with no
    precomputed snapshot: a whale asset can exceed the query timeout.

    Args:
        unit (str):
        network (GetAssetHolderAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetHolderAccountPageDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        unit=unit,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unit: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetHolderAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssetHolderAccountPageDto | ErrorResponse | None:
    """List the stake accounts holding a native asset

     Holdings of the asset grouped by stake account, largest first. A wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise or script address) has no account to belong to and appears under its own payment address
    instead. Offset-paged behind an opaque cursor: the sort key is a sum over the live UTxO set, so page
    stability is best-effort and a holding that changes between page fetches can shift across a page
    boundary. Served by YACI direct SQL with no provider fallback and, unlike /holders, with no
    precomputed snapshot: a whale asset can exceed the query timeout.

    Args:
        unit (str):
        network (GetAssetHolderAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetHolderAccountPageDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            unit=unit,
            client=client,
            network=network,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
