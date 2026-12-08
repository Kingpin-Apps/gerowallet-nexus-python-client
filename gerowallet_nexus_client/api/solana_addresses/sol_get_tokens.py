from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_tokens_network import SolGetTokensNetwork
from ...models.solana_token_balance_dto import SolanaTokenBalanceDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: SolGetTokensNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/addresses/{address}/tokens".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[SolanaTokenBalanceDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = SolanaTokenBalanceDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[SolanaTokenBalanceDto]]:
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
    network: SolGetTokensNetwork | Unset = UNSET,
) -> Response[list[SolanaTokenBalanceDto]]:
    """List SPL token balances

     Non-zero SPL Token and Token-2022 balances owned by the address. Served from the Nexus indexer when
    it is current (then `tokenAccount` and `programId` are null), otherwise from RPC
    `getTokenAccountsByOwner`, one entry per token account. `amount` is a base-unit decimal string.

    Args:
        address (str):
        network (SolGetTokensNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[SolanaTokenBalanceDto]]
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
    network: SolGetTokensNetwork | Unset = UNSET,
) -> list[SolanaTokenBalanceDto] | None:
    """List SPL token balances

     Non-zero SPL Token and Token-2022 balances owned by the address. Served from the Nexus indexer when
    it is current (then `tokenAccount` and `programId` are null), otherwise from RPC
    `getTokenAccountsByOwner`, one entry per token account. `amount` is a base-unit decimal string.

    Args:
        address (str):
        network (SolGetTokensNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[SolanaTokenBalanceDto]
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
    network: SolGetTokensNetwork | Unset = UNSET,
) -> Response[list[SolanaTokenBalanceDto]]:
    """List SPL token balances

     Non-zero SPL Token and Token-2022 balances owned by the address. Served from the Nexus indexer when
    it is current (then `tokenAccount` and `programId` are null), otherwise from RPC
    `getTokenAccountsByOwner`, one entry per token account. `amount` is a base-unit decimal string.

    Args:
        address (str):
        network (SolGetTokensNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[SolanaTokenBalanceDto]]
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
    network: SolGetTokensNetwork | Unset = UNSET,
) -> list[SolanaTokenBalanceDto] | None:
    """List SPL token balances

     Non-zero SPL Token and Token-2022 balances owned by the address. Served from the Nexus indexer when
    it is current (then `tokenAccount` and `programId` are null), otherwise from RPC
    `getTokenAccountsByOwner`, one entry per token account. `amount` is a base-unit decimal string.

    Args:
        address (str):
        network (SolGetTokensNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[SolanaTokenBalanceDto]
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
        )
    ).parsed
