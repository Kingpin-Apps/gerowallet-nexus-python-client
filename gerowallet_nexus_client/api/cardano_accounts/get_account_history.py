from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_history_page_dto import AccountHistoryPageDto
from ...models.error_response import ErrorResponse
from ...models.get_account_history_network import GetAccountHistoryNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    network: GetAccountHistoryNetwork | Unset = UNSET,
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
        "url": "/api/account/{stake_address}/history".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AccountHistoryPageDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AccountHistoryPageDto.from_dict(response.json())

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
) -> Response[AccountHistoryPageDto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountHistoryNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AccountHistoryPageDto | ErrorResponse]:
    """Get a stake account balance by epoch

     The account's active stake and delegated pool for every epoch it has been snapshotted in, newest
    epoch first. These are the ledger's own stake snapshots, so an epoch appears only once the snapshot
    for it was taken. Keyset-paged: pass the response's nextCursor back as the cursor parameter to
    continue. The cursor is opaque and endpoint-specific; do not construct or parse one. Served by
    cardano-db-sync direct SQL with no provider fallback.

    Args:
        stake_address (str):
        network (GetAccountHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountHistoryPageDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountHistoryNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AccountHistoryPageDto | ErrorResponse | None:
    """Get a stake account balance by epoch

     The account's active stake and delegated pool for every epoch it has been snapshotted in, newest
    epoch first. These are the ledger's own stake snapshots, so an epoch appears only once the snapshot
    for it was taken. Keyset-paged: pass the response's nextCursor back as the cursor parameter to
    continue. The cursor is opaque and endpoint-specific; do not construct or parse one. Served by
    cardano-db-sync direct SQL with no provider fallback.

    Args:
        stake_address (str):
        network (GetAccountHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountHistoryPageDto | ErrorResponse
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        network=network,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountHistoryNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AccountHistoryPageDto | ErrorResponse]:
    """Get a stake account balance by epoch

     The account's active stake and delegated pool for every epoch it has been snapshotted in, newest
    epoch first. These are the ledger's own stake snapshots, so an epoch appears only once the snapshot
    for it was taken. Keyset-paged: pass the response's nextCursor back as the cursor parameter to
    continue. The cursor is opaque and endpoint-specific; do not construct or parse one. Served by
    cardano-db-sync direct SQL with no provider fallback.

    Args:
        stake_address (str):
        network (GetAccountHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountHistoryPageDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountHistoryNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AccountHistoryPageDto | ErrorResponse | None:
    """Get a stake account balance by epoch

     The account's active stake and delegated pool for every epoch it has been snapshotted in, newest
    epoch first. These are the ledger's own stake snapshots, so an epoch appears only once the snapshot
    for it was taken. Keyset-paged: pass the response's nextCursor back as the cursor parameter to
    continue. The cursor is opaque and endpoint-specific; do not construct or parse one. Served by
    cardano-db-sync direct SQL with no provider fallback.

    Args:
        stake_address (str):
        network (GetAccountHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountHistoryPageDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            network=network,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
