from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_transaction_network import SolGetTransactionNetwork
from ...models.solana_transaction_dto import SolanaTransactionDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    signature: str,
    *,
    network: SolGetTransactionNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/txs/{signature}".format(
            signature=quote(str(signature), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaTransactionDto | None:
    if response.status_code == 200:
        response_200 = SolanaTransactionDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SolanaTransactionDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    signature: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransactionNetwork | Unset = UNSET,
) -> Response[SolanaTransactionDto]:
    """Get transaction

     A confirmed transaction (RPC `getTransaction`, versioned transactions included): status, fee,
    account keys (lookup-table addresses appended), SOL and token balances before and after, and log
    messages. 404 when the node does not know the signature.

    Args:
        signature (str):
        network (SolGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaTransactionDto]
    """

    kwargs = _get_kwargs(
        signature=signature,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    signature: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransactionNetwork | Unset = UNSET,
) -> SolanaTransactionDto | None:
    """Get transaction

     A confirmed transaction (RPC `getTransaction`, versioned transactions included): status, fee,
    account keys (lookup-table addresses appended), SOL and token balances before and after, and log
    messages. 404 when the node does not know the signature.

    Args:
        signature (str):
        network (SolGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaTransactionDto
    """

    return sync_detailed(
        signature=signature,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    signature: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransactionNetwork | Unset = UNSET,
) -> Response[SolanaTransactionDto]:
    """Get transaction

     A confirmed transaction (RPC `getTransaction`, versioned transactions included): status, fee,
    account keys (lookup-table addresses appended), SOL and token balances before and after, and log
    messages. 404 when the node does not know the signature.

    Args:
        signature (str):
        network (SolGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaTransactionDto]
    """

    kwargs = _get_kwargs(
        signature=signature,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    signature: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransactionNetwork | Unset = UNSET,
) -> SolanaTransactionDto | None:
    """Get transaction

     A confirmed transaction (RPC `getTransaction`, versioned transactions included): status, fee,
    account keys (lookup-table addresses appended), SOL and token balances before and after, and log
    messages. 404 when the node does not know the signature.

    Args:
        signature (str):
        network (SolGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaTransactionDto
    """

    return (
        await asyncio_detailed(
            signature=signature,
            client=client,
            network=network,
        )
    ).parsed
