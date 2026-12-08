from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_protocol_stats_report import MarketDataProtocolStatsReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    window: str | Unset = "24h",
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["window"] = window

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/protocols",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataProtocolStatsReport | None:
    if response.status_code == 200:
        response_200 = MarketDataProtocolStatsReport.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataProtocolStatsReport]:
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
    network: str | Unset = UNSET,
) -> Response[MarketDataProtocolStatsReport]:
    """DEX protocol stats

     TVL, pool count, volume and trade count per DEX and in total, for window 24h (default), 7d or 30d
    ending now, with the same figures for the window just before it (previousVolumeAda, previousTrades).
    TVL is the ADA value locked in each DEX's ADA-paired pools now; token/token pools carry none. Volume
    and trades count executed trades only; organicVolumeAda leaves out trades flagged as arbitrage. Rows
    are ordered by TVL, then volume. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataProtocolStatsReport]
    """

    kwargs = _get_kwargs(
        window=window,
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
    network: str | Unset = UNSET,
) -> MarketDataProtocolStatsReport | None:
    """DEX protocol stats

     TVL, pool count, volume and trade count per DEX and in total, for window 24h (default), 7d or 30d
    ending now, with the same figures for the window just before it (previousVolumeAda, previousTrades).
    TVL is the ADA value locked in each DEX's ADA-paired pools now; token/token pools carry none. Volume
    and trades count executed trades only; organicVolumeAda leaves out trades flagged as arbitrage. Rows
    are ordered by TVL, then volume. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataProtocolStatsReport
    """

    return sync_detailed(
        client=client,
        window=window,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    network: str | Unset = UNSET,
) -> Response[MarketDataProtocolStatsReport]:
    """DEX protocol stats

     TVL, pool count, volume and trade count per DEX and in total, for window 24h (default), 7d or 30d
    ending now, with the same figures for the window just before it (previousVolumeAda, previousTrades).
    TVL is the ADA value locked in each DEX's ADA-paired pools now; token/token pools carry none. Volume
    and trades count executed trades only; organicVolumeAda leaves out trades flagged as arbitrage. Rows
    are ordered by TVL, then volume. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataProtocolStatsReport]
    """

    kwargs = _get_kwargs(
        window=window,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "24h",
    network: str | Unset = UNSET,
) -> MarketDataProtocolStatsReport | None:
    """DEX protocol stats

     TVL, pool count, volume and trade count per DEX and in total, for window 24h (default), 7d or 30d
    ending now, with the same figures for the window just before it (previousVolumeAda, previousTrades).
    TVL is the ADA value locked in each DEX's ADA-paired pools now; token/token pools carry none. Volume
    and trades count executed trades only; organicVolumeAda leaves out trades flagged as arbitrage. Rows
    are ordered by TVL, then volume. Refreshed at most once a minute.

    Args:
        window (str | Unset):  Default: '24h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataProtocolStatsReport
    """

    return (
        await asyncio_detailed(
            client=client,
            window=window,
            network=network,
        )
    ).parsed
