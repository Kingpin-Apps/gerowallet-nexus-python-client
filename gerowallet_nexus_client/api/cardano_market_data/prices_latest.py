from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_latest_prices_response import MarketDataLatestPricesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    symbols: list[str] | Unset = UNSET,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_symbols: list[str] | Unset = UNSET
    if not isinstance(symbols, Unset):
        json_symbols = symbols

    params["symbols"] = json_symbols

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/prices/latest",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataLatestPricesResponse | None:
    if response.status_code == 200:
        response_200 = MarketDataLatestPricesResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataLatestPricesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    symbols: list[str] | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[MarketDataLatestPricesResponse]:
    """Latest token prices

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
        symbols (list[str] | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataLatestPricesResponse]
    """

    kwargs = _get_kwargs(
        symbols=symbols,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    symbols: list[str] | Unset = UNSET,
    network: str | Unset = UNSET,
) -> MarketDataLatestPricesResponse | None:
    """Latest token prices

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
        symbols (list[str] | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataLatestPricesResponse
    """

    return sync_detailed(
        client=client,
        symbols=symbols,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    symbols: list[str] | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[MarketDataLatestPricesResponse]:
    """Latest token prices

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
        symbols (list[str] | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataLatestPricesResponse]
    """

    kwargs = _get_kwargs(
        symbols=symbols,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    symbols: list[str] | Unset = UNSET,
    network: str | Unset = UNSET,
) -> MarketDataLatestPricesResponse | None:
    """Latest token prices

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
        symbols (list[str] | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataLatestPricesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            symbols=symbols,
            network=network,
        )
    ).parsed
