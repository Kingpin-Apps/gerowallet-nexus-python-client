from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_order_book import MarketDataOrderBook
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pool_id: str,
    *,
    levels: int | Unset = 10,
    show_crossed: bool | Unset = False,
    show_outliers: bool | Unset = False,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["levels"] = levels

    params["showCrossed"] = show_crossed

    params["showOutliers"] = show_outliers

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/orderbook/{pool_id}".format(
            pool_id=quote(str(pool_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> MarketDataOrderBook | None:
    if response.status_code == 200:
        response_200 = MarketDataOrderBook.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataOrderBook]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    levels: int | Unset = 10,
    show_crossed: bool | Unset = False,
    show_outliers: bool | Unset = False,
    network: str | Unset = UNSET,
) -> Response[MarketDataOrderBook]:
    """Real limit order book for a pool

    Args:
        pool_id (str):
        levels (int | Unset):  Default: 10.
        show_crossed (bool | Unset):  Default: False.
        show_outliers (bool | Unset):  Default: False.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataOrderBook]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        levels=levels,
        show_crossed=show_crossed,
        show_outliers=show_outliers,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    levels: int | Unset = 10,
    show_crossed: bool | Unset = False,
    show_outliers: bool | Unset = False,
    network: str | Unset = UNSET,
) -> MarketDataOrderBook | None:
    """Real limit order book for a pool

    Args:
        pool_id (str):
        levels (int | Unset):  Default: 10.
        show_crossed (bool | Unset):  Default: False.
        show_outliers (bool | Unset):  Default: False.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataOrderBook
    """

    return sync_detailed(
        pool_id=pool_id,
        client=client,
        levels=levels,
        show_crossed=show_crossed,
        show_outliers=show_outliers,
        network=network,
    ).parsed


async def asyncio_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    levels: int | Unset = 10,
    show_crossed: bool | Unset = False,
    show_outliers: bool | Unset = False,
    network: str | Unset = UNSET,
) -> Response[MarketDataOrderBook]:
    """Real limit order book for a pool

    Args:
        pool_id (str):
        levels (int | Unset):  Default: 10.
        show_crossed (bool | Unset):  Default: False.
        show_outliers (bool | Unset):  Default: False.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataOrderBook]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        levels=levels,
        show_crossed=show_crossed,
        show_outliers=show_outliers,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    levels: int | Unset = 10,
    show_crossed: bool | Unset = False,
    show_outliers: bool | Unset = False,
    network: str | Unset = UNSET,
) -> MarketDataOrderBook | None:
    """Real limit order book for a pool

    Args:
        pool_id (str):
        levels (int | Unset):  Default: 10.
        show_crossed (bool | Unset):  Default: False.
        show_outliers (bool | Unset):  Default: False.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataOrderBook
    """

    return (
        await asyncio_detailed(
            pool_id=pool_id,
            client=client,
            levels=levels,
            show_crossed=show_crossed,
            show_outliers=show_outliers,
            network=network,
        )
    ).parsed
