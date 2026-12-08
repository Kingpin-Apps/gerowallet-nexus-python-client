from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_token_price import MarketDataTokenPrice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/market/prices",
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
    network: str | Unset = UNSET,
) -> Response[list[MarketDataTokenPrice]]:
    """All current token prices

     Each asset row carries a boolean `quarantined`. When `true`, the price was replaced by the upstream
    guard because recent trades disagreed with the pool price by more than 15%: `priceUsd` and
    `priceAda` then hold a median of recent trades, and the `priceChange*` fields are computed from that
    replaced value. Such a value is under review and must not be presented as a live price; show it as
    unavailable or flag it as under review.

    A row may also carry a string `source`. It is absent for ordinary chain-indexed tokens.
    `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` marks a launchpad token that graduated to an on-chain pool
    and is indexed like any other token: its price, candles and swaps come from that pool. `SNEKFUN` or
    `SOLADA` marks the rows of the launchpad lists `/api/market/snekfun` and `/api/market/solada`. A
    launchpad token always has `verified` set to `false` because it is not in the Cardano token registry
    (CIP-26); that says nothing about its price.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataTokenPrice]]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> list[MarketDataTokenPrice] | None:
    """All current token prices

     Each asset row carries a boolean `quarantined`. When `true`, the price was replaced by the upstream
    guard because recent trades disagreed with the pool price by more than 15%: `priceUsd` and
    `priceAda` then hold a median of recent trades, and the `priceChange*` fields are computed from that
    replaced value. Such a value is under review and must not be presented as a live price; show it as
    unavailable or flag it as under review.

    A row may also carry a string `source`. It is absent for ordinary chain-indexed tokens.
    `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` marks a launchpad token that graduated to an on-chain pool
    and is indexed like any other token: its price, candles and swaps come from that pool. `SNEKFUN` or
    `SOLADA` marks the rows of the launchpad lists `/api/market/snekfun` and `/api/market/solada`. A
    launchpad token always has `verified` set to `false` because it is not in the Cardano token registry
    (CIP-26); that says nothing about its price.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataTokenPrice]
    """

    return sync_detailed(
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataTokenPrice]]:
    """All current token prices

     Each asset row carries a boolean `quarantined`. When `true`, the price was replaced by the upstream
    guard because recent trades disagreed with the pool price by more than 15%: `priceUsd` and
    `priceAda` then hold a median of recent trades, and the `priceChange*` fields are computed from that
    replaced value. Such a value is under review and must not be presented as a live price; show it as
    unavailable or flag it as under review.

    A row may also carry a string `source`. It is absent for ordinary chain-indexed tokens.
    `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` marks a launchpad token that graduated to an on-chain pool
    and is indexed like any other token: its price, candles and swaps come from that pool. `SNEKFUN` or
    `SOLADA` marks the rows of the launchpad lists `/api/market/snekfun` and `/api/market/solada`. A
    launchpad token always has `verified` set to `false` because it is not in the Cardano token registry
    (CIP-26); that says nothing about its price.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataTokenPrice]]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> list[MarketDataTokenPrice] | None:
    """All current token prices

     Each asset row carries a boolean `quarantined`. When `true`, the price was replaced by the upstream
    guard because recent trades disagreed with the pool price by more than 15%: `priceUsd` and
    `priceAda` then hold a median of recent trades, and the `priceChange*` fields are computed from that
    replaced value. Such a value is under review and must not be presented as a live price; show it as
    unavailable or flag it as under review.

    A row may also carry a string `source`. It is absent for ordinary chain-indexed tokens.
    `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` marks a launchpad token that graduated to an on-chain pool
    and is indexed like any other token: its price, candles and swaps come from that pool. `SNEKFUN` or
    `SOLADA` marks the rows of the launchpad lists `/api/market/snekfun` and `/api/market/solada`. A
    launchpad token always has `verified` set to `false` because it is not in the Cardano token registry
    (CIP-26); that says nothing about its price.

    Args:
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
            network=network,
        )
    ).parsed
