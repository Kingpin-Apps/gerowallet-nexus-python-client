from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_accounts_network import SolGetAccountsNetwork
from ...models.solana_accounts_dto import SolanaAccountsDto
from ...models.solana_accounts_request import SolanaAccountsRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SolanaAccountsRequest,
    network: SolGetAccountsNetwork | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/sol/accounts",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaAccountsDto | None:
    if response.status_code == 200:
        response_200 = SolanaAccountsDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[SolanaAccountsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaAccountsRequest,
    network: SolGetAccountsNetwork | Unset = UNSET,
) -> Response[SolanaAccountsDto]:
    """Get accounts

     Up to 100 accounts in one RPC `getMultipleAccounts` call at commitment `confirmed`, in the order
    requested: owner program, lamports, executable, size and, where the node can decode the account
    (`jsonParsed`: token accounts, mints, address lookup tables, ...), its parsed data. Raw data is
    never returned. A missing account has `exists: false`.

    Args:
        network (SolGetAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaAccountsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaAccountsDto]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaAccountsRequest,
    network: SolGetAccountsNetwork | Unset = UNSET,
) -> SolanaAccountsDto | None:
    """Get accounts

     Up to 100 accounts in one RPC `getMultipleAccounts` call at commitment `confirmed`, in the order
    requested: owner program, lamports, executable, size and, where the node can decode the account
    (`jsonParsed`: token accounts, mints, address lookup tables, ...), its parsed data. Raw data is
    never returned. A missing account has `exists: false`.

    Args:
        network (SolGetAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaAccountsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaAccountsDto
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaAccountsRequest,
    network: SolGetAccountsNetwork | Unset = UNSET,
) -> Response[SolanaAccountsDto]:
    """Get accounts

     Up to 100 accounts in one RPC `getMultipleAccounts` call at commitment `confirmed`, in the order
    requested: owner program, lamports, executable, size and, where the node can decode the account
    (`jsonParsed`: token accounts, mints, address lookup tables, ...), its parsed data. Raw data is
    never returned. A missing account has `exists: false`.

    Args:
        network (SolGetAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaAccountsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaAccountsDto]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaAccountsRequest,
    network: SolGetAccountsNetwork | Unset = UNSET,
) -> SolanaAccountsDto | None:
    """Get accounts

     Up to 100 accounts in one RPC `getMultipleAccounts` call at commitment `confirmed`, in the order
    requested: owner program, lamports, executable, size and, where the node can decode the account
    (`jsonParsed`: token accounts, mints, address lookup tables, ...), its parsed data. Raw data is
    never returned. A missing account has `exists: false`.

    Args:
        network (SolGetAccountsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaAccountsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaAccountsDto
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
