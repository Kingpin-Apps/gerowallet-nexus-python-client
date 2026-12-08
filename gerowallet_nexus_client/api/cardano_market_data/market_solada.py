from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_token_price import MarketDataTokenPrice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 0,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/market/solada",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataTokenPrice] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataTokenPrice.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataTokenPrice]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 0,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataTokenPrice]]:
    """Solada launchpad tokens

     Tokens launched on Solada: those still on their off-chain bonding curve, priced by Solada, plus
    those that graduated to an on-chain pool. A bare array of price rows (the same shape as
    `/api/market/prices`, no envelope). Rows here carry `source` `SOLADA`; a graduate is also indexed
    from its pool, from the block that creates the pool, and appears in the main price lists with
    `source` `SOLADA_GRADUATE`. `verified` is always `false`, because launchpad tokens are not in the
    Cardano token registry (CIP-26), not because the price is in doubt. `limit` is 0 to 500 (0 returns
    all, capped at 500). The list is refreshed server-side every 30 seconds. `logo` is a thumbnail URL
    on the market-data host.

    Args:
        limit (int | Unset):  Default: 0.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataTokenPrice]]
    """

    kwargs = _get_kwargs(
        limit=limit,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 0,
    network: str | Unset = UNSET,
) -> list[MarketDataTokenPrice] | None:
    """Solada launchpad tokens

     Tokens launched on Solada: those still on their off-chain bonding curve, priced by Solada, plus
    those that graduated to an on-chain pool. A bare array of price rows (the same shape as
    `/api/market/prices`, no envelope). Rows here carry `source` `SOLADA`; a graduate is also indexed
    from its pool, from the block that creates the pool, and appears in the main price lists with
    `source` `SOLADA_GRADUATE`. `verified` is always `false`, because launchpad tokens are not in the
    Cardano token registry (CIP-26), not because the price is in doubt. `limit` is 0 to 500 (0 returns
    all, capped at 500). The list is refreshed server-side every 30 seconds. `logo` is a thumbnail URL
    on the market-data host.

    Args:
        limit (int | Unset):  Default: 0.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataTokenPrice]
    """

    return sync_detailed(
        client=client,
        limit=limit,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 0,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataTokenPrice]]:
    """Solada launchpad tokens

     Tokens launched on Solada: those still on their off-chain bonding curve, priced by Solada, plus
    those that graduated to an on-chain pool. A bare array of price rows (the same shape as
    `/api/market/prices`, no envelope). Rows here carry `source` `SOLADA`; a graduate is also indexed
    from its pool, from the block that creates the pool, and appears in the main price lists with
    `source` `SOLADA_GRADUATE`. `verified` is always `false`, because launchpad tokens are not in the
    Cardano token registry (CIP-26), not because the price is in doubt. `limit` is 0 to 500 (0 returns
    all, capped at 500). The list is refreshed server-side every 30 seconds. `logo` is a thumbnail URL
    on the market-data host.

    Args:
        limit (int | Unset):  Default: 0.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataTokenPrice]]
    """

    kwargs = _get_kwargs(
        limit=limit,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 0,
    network: str | Unset = UNSET,
) -> list[MarketDataTokenPrice] | None:
    """Solada launchpad tokens

     Tokens launched on Solada: those still on their off-chain bonding curve, priced by Solada, plus
    those that graduated to an on-chain pool. A bare array of price rows (the same shape as
    `/api/market/prices`, no envelope). Rows here carry `source` `SOLADA`; a graduate is also indexed
    from its pool, from the block that creates the pool, and appears in the main price lists with
    `source` `SOLADA_GRADUATE`. `verified` is always `false`, because launchpad tokens are not in the
    Cardano token registry (CIP-26), not because the price is in doubt. `limit` is 0 to 500 (0 returns
    all, capped at 500). The list is refreshed server-side every 30 seconds. `logo` is a thumbnail URL
    on the market-data host.

    Args:
        limit (int | Unset):  Default: 0.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataTokenPrice]
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            network=network,
        )
    ).parsed
