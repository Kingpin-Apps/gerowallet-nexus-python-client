from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_holder_account_page_dto import AssetHolderAccountPageDto
from ...models.error_response import ErrorResponse
from ...models.get_policy_accounts_network import GetPolicyAccountsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    policy_id: str,
    *,
    network: GetPolicyAccountsNetwork | Unset = UNSET,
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
        "url": "/api/policy/{policy_id}/accounts".format(
            policy_id=quote(str(policy_id), safe=""),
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

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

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
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssetHolderAccountPageDto | ErrorResponse]:
    """List stake accounts holding assets of a policy

     The same holdings as /addresses, grouped by stake account: a wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise, pointer, or Byron address) has no account to belong to and appears under its own
    payment address instead. Offset-paged behind an opaque cursor with best-effort page stability when
    holdings change. On mainnet, preview, and preprod, aggregates positive current balances across the
    policy before sorting and paging, without scanning historical outputs. Cost scales with the policy's
    current holdings, not its transaction history or page size. Other configured networks retain the
    live-UTxO aggregation with an 8-second query budget. Current-balance reads require a fresh stored
    tip and a matching balance marker; otherwise they return 503. Served by YACI direct SQL with no
    provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyAccountsNetwork | Unset): Accepts either the value listed here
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
        policy_id=policy_id,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssetHolderAccountPageDto | ErrorResponse | None:
    """List stake accounts holding assets of a policy

     The same holdings as /addresses, grouped by stake account: a wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise, pointer, or Byron address) has no account to belong to and appears under its own
    payment address instead. Offset-paged behind an opaque cursor with best-effort page stability when
    holdings change. On mainnet, preview, and preprod, aggregates positive current balances across the
    policy before sorting and paging, without scanning historical outputs. Cost scales with the policy's
    current holdings, not its transaction history or page size. Other configured networks retain the
    live-UTxO aggregation with an 8-second query budget. Current-balance reads require a fresh stored
    tip and a matching balance marker; otherwise they return 503. Served by YACI direct SQL with no
    provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyAccountsNetwork | Unset): Accepts either the value listed here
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
        policy_id=policy_id,
        client=client,
        network=network,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssetHolderAccountPageDto | ErrorResponse]:
    """List stake accounts holding assets of a policy

     The same holdings as /addresses, grouped by stake account: a wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise, pointer, or Byron address) has no account to belong to and appears under its own
    payment address instead. Offset-paged behind an opaque cursor with best-effort page stability when
    holdings change. On mainnet, preview, and preprod, aggregates positive current balances across the
    policy before sorting and paging, without scanning historical outputs. Cost scales with the policy's
    current holdings, not its transaction history or page size. Other configured networks retain the
    live-UTxO aggregation with an 8-second query budget. Current-balance reads require a fresh stored
    tip and a matching balance marker; otherwise they return 503. Served by YACI direct SQL with no
    provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyAccountsNetwork | Unset): Accepts either the value listed here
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
        policy_id=policy_id,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyAccountsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssetHolderAccountPageDto | ErrorResponse | None:
    """List stake accounts holding assets of a policy

     The same holdings as /addresses, grouped by stake account: a wallet spread over many payment
    addresses appears once, under its stake address. A holding whose outputs carry no stake part
    (enterprise, pointer, or Byron address) has no account to belong to and appears under its own
    payment address instead. Offset-paged behind an opaque cursor with best-effort page stability when
    holdings change. On mainnet, preview, and preprod, aggregates positive current balances across the
    policy before sorting and paging, without scanning historical outputs. Cost scales with the policy's
    current holdings, not its transaction history or page size. Other configured networks retain the
    live-UTxO aggregation with an 8-second query budget. Current-balance reads require a fresh stored
    tip and a matching balance marker; otherwise they return 503. Served by YACI direct SQL with no
    provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyAccountsNetwork | Unset): Accepts either the value listed here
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
            policy_id=policy_id,
            client=client,
            network=network,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
