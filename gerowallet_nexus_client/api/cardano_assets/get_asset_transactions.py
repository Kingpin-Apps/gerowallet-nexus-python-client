from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_transaction_page_dto import AssetTransactionPageDto
from ...models.error_response import ErrorResponse
from ...models.get_asset_transactions_network import GetAssetTransactionsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    unit: str,
    *,
    network: GetAssetTransactionsNetwork | Unset = UNSET,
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
        "url": "/api/assets/{unit}/transactions".format(
            unit=quote(str(unit), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AssetTransactionPageDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AssetTransactionPageDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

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
) -> Response[AssetTransactionPageDto | ErrorResponse]:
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
    network: GetAssetTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssetTransactionPageDto | ErrorResponse]:
    """List transactions that moved a native asset

     Every transaction that put the asset into an output or minted or burned it, newest first. A
    transaction that only spent the asset appears through the output it created, and a burn appears
    through the mint branch, so between them the two cover every transaction the asset takes part in.
    Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The cursor is
    opaque and endpoint-specific; do not construct or parse one. A page can be SHORTER than the
    requested limit and still carry a cursor, because one transaction can hold the asset in several
    outputs; keep following the cursor until it is absent rather than until a page comes back short.
    Served by cardano-db-sync direct SQL with no provider fallback.

    Args:
        unit (str):
        network (GetAssetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetTransactionPageDto | ErrorResponse]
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
    network: GetAssetTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssetTransactionPageDto | ErrorResponse | None:
    """List transactions that moved a native asset

     Every transaction that put the asset into an output or minted or burned it, newest first. A
    transaction that only spent the asset appears through the output it created, and a burn appears
    through the mint branch, so between them the two cover every transaction the asset takes part in.
    Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The cursor is
    opaque and endpoint-specific; do not construct or parse one. A page can be SHORTER than the
    requested limit and still carry a cursor, because one transaction can hold the asset in several
    outputs; keep following the cursor until it is absent rather than until a page comes back short.
    Served by cardano-db-sync direct SQL with no provider fallback.

    Args:
        unit (str):
        network (GetAssetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetTransactionPageDto | ErrorResponse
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
    network: GetAssetTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssetTransactionPageDto | ErrorResponse]:
    """List transactions that moved a native asset

     Every transaction that put the asset into an output or minted or burned it, newest first. A
    transaction that only spent the asset appears through the output it created, and a burn appears
    through the mint branch, so between them the two cover every transaction the asset takes part in.
    Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The cursor is
    opaque and endpoint-specific; do not construct or parse one. A page can be SHORTER than the
    requested limit and still carry a cursor, because one transaction can hold the asset in several
    outputs; keep following the cursor until it is absent rather than until a page comes back short.
    Served by cardano-db-sync direct SQL with no provider fallback.

    Args:
        unit (str):
        network (GetAssetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetTransactionPageDto | ErrorResponse]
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
    network: GetAssetTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssetTransactionPageDto | ErrorResponse | None:
    """List transactions that moved a native asset

     Every transaction that put the asset into an output or minted or burned it, newest first. A
    transaction that only spent the asset appears through the output it created, and a burn appears
    through the mint branch, so between them the two cover every transaction the asset takes part in.
    Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The cursor is
    opaque and endpoint-specific; do not construct or parse one. A page can be SHORTER than the
    requested limit and still carry a cursor, because one transaction can hold the asset in several
    outputs; keep following the cursor until it is absent rather than until a page comes back short.
    Served by cardano-db-sync direct SQL with no provider fallback.

    Args:
        unit (str):
        network (GetAssetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetTransactionPageDto | ErrorResponse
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
