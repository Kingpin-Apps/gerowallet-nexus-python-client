import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_price_history import MarketDataPriceHistory
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    time: datetime.datetime,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_time = time.isoformat()
    params["time"] = json_time

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/market/history/{asset_id}/at".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataPriceHistory | None:
    if response.status_code == 200:
        response_200 = MarketDataPriceHistory.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataPriceHistory]:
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
    time: datetime.datetime,
    network: str | Unset = UNSET,
) -> Response[MarketDataPriceHistory]:
    """Token price at a specific timestamp

    Args:
        asset_id (str):
        time (datetime.datetime):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataPriceHistory]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        time=time,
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
    time: datetime.datetime,
    network: str | Unset = UNSET,
) -> MarketDataPriceHistory | None:
    """Token price at a specific timestamp

    Args:
        asset_id (str):
        time (datetime.datetime):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataPriceHistory
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        time=time,
        network=network,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    time: datetime.datetime,
    network: str | Unset = UNSET,
) -> Response[MarketDataPriceHistory]:
    """Token price at a specific timestamp

    Args:
        asset_id (str):
        time (datetime.datetime):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataPriceHistory]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        time=time,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    time: datetime.datetime,
    network: str | Unset = UNSET,
) -> MarketDataPriceHistory | None:
    """Token price at a specific timestamp

    Args:
        asset_id (str):
        time (datetime.datetime):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataPriceHistory
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            time=time,
            network=network,
        )
    ).parsed
