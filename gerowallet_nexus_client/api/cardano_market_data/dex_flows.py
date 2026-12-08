from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_flow_report import MarketDataFlowReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    window: str | Unset = "24h",
    asset_id: str | Unset = UNSET,
    sort: str | Unset = "net",
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["window"] = window

    params["assetId"] = asset_id

    params["sort"] = sort

    params["limit"] = limit

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/flows",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> MarketDataFlowReport | None:
    if response.status_code == 200:
        response_200 = MarketDataFlowReport.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataFlowReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    asset_id: str | Unset = UNSET,
    sort: str | Unset = "net",
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> Response[MarketDataFlowReport]:
    """DEX token flows

     ADA flow into and out of each token over window 24h (default), 7d or 30d ending now: buyVolumeAda,
    sellVolumeAda, netFlowAda (positive when ADA went in), buys, sells, distinct buyers and sellers, and
    the same volumes by trade size (bySize: <1k, 1k-10k, 10k-100k, >=100k ADA per trade), plus a total
    over every token the filter keeps. Counts executed ADA-pair trades; token/token legs and trades
    flagged as arbitrage are left out. assetId filters; sort is net (largest inflow first, default),
    outflow or volume; limit 1 to 200, default 50. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        asset_id (str | Unset):
        sort (str | Unset):  Default: 'net'.
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataFlowReport]
    """

    kwargs = _get_kwargs(
        window=window,
        asset_id=asset_id,
        sort=sort,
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
    window: str | Unset = "24h",
    asset_id: str | Unset = UNSET,
    sort: str | Unset = "net",
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> MarketDataFlowReport | None:
    """DEX token flows

     ADA flow into and out of each token over window 24h (default), 7d or 30d ending now: buyVolumeAda,
    sellVolumeAda, netFlowAda (positive when ADA went in), buys, sells, distinct buyers and sellers, and
    the same volumes by trade size (bySize: <1k, 1k-10k, 10k-100k, >=100k ADA per trade), plus a total
    over every token the filter keeps. Counts executed ADA-pair trades; token/token legs and trades
    flagged as arbitrage are left out. assetId filters; sort is net (largest inflow first, default),
    outflow or volume; limit 1 to 200, default 50. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        asset_id (str | Unset):
        sort (str | Unset):  Default: 'net'.
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataFlowReport
    """

    return sync_detailed(
        client=client,
        window=window,
        asset_id=asset_id,
        sort=sort,
        limit=limit,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    asset_id: str | Unset = UNSET,
    sort: str | Unset = "net",
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> Response[MarketDataFlowReport]:
    """DEX token flows

     ADA flow into and out of each token over window 24h (default), 7d or 30d ending now: buyVolumeAda,
    sellVolumeAda, netFlowAda (positive when ADA went in), buys, sells, distinct buyers and sellers, and
    the same volumes by trade size (bySize: <1k, 1k-10k, 10k-100k, >=100k ADA per trade), plus a total
    over every token the filter keeps. Counts executed ADA-pair trades; token/token legs and trades
    flagged as arbitrage are left out. assetId filters; sort is net (largest inflow first, default),
    outflow or volume; limit 1 to 200, default 50. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        asset_id (str | Unset):
        sort (str | Unset):  Default: 'net'.
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataFlowReport]
    """

    kwargs = _get_kwargs(
        window=window,
        asset_id=asset_id,
        sort=sort,
        limit=limit,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    asset_id: str | Unset = UNSET,
    sort: str | Unset = "net",
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> MarketDataFlowReport | None:
    """DEX token flows

     ADA flow into and out of each token over window 24h (default), 7d or 30d ending now: buyVolumeAda,
    sellVolumeAda, netFlowAda (positive when ADA went in), buys, sells, distinct buyers and sellers, and
    the same volumes by trade size (bySize: <1k, 1k-10k, 10k-100k, >=100k ADA per trade), plus a total
    over every token the filter keeps. Counts executed ADA-pair trades; token/token legs and trades
    flagged as arbitrage are left out. assetId filters; sort is net (largest inflow first, default),
    outflow or volume; limit 1 to 200, default 50. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        asset_id (str | Unset):
        sort (str | Unset):  Default: 'net'.
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataFlowReport
    """

    return (
        await asyncio_detailed(
            client=client,
            window=window,
            asset_id=asset_id,
            sort=sort,
            limit=limit,
            network=network,
        )
    ).parsed
