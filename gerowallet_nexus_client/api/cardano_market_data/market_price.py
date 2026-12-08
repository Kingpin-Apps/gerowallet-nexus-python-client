from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_token_price import MarketDataTokenPrice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/market/prices/{asset_id}".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> MarketDataTokenPrice | None:
    if response.status_code == 200:
        response_200 = MarketDataTokenPrice.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataTokenPrice]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[MarketDataTokenPrice]:
    """Single token price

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
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataTokenPrice]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> MarketDataTokenPrice | None:
    """Single token price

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
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataTokenPrice
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[MarketDataTokenPrice]:
    """Single token price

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
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataTokenPrice]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> MarketDataTokenPrice | None:
    """Single token price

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
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataTokenPrice
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            network=network,
        )
    ).parsed
