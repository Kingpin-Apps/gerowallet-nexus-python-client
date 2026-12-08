from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_order_history_page import MarketDataOrderHistoryPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dex: str,
    *,
    status: str | Unset = UNSET,
    page: int | Unset = 0,
    size: int | Unset = 20,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["status"] = status

    params["page"] = page

    params["size"] = size

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/orders/dex/{dex}".format(
            dex=quote(str(dex), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataOrderHistoryPage | None:
    if response.status_code == 200:
        response_200 = MarketDataOrderHistoryPage.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataOrderHistoryPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dex: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 0,
    size: int | Unset = 20,
    network: str | Unset = UNSET,
) -> Response[MarketDataOrderHistoryPage]:
    """Orders filtered by DEX

    Args:
        dex (str):
        status (str | Unset):
        page (int | Unset):  Default: 0.
        size (int | Unset):  Default: 20.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataOrderHistoryPage]
    """

    kwargs = _get_kwargs(
        dex=dex,
        status=status,
        page=page,
        size=size,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dex: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 0,
    size: int | Unset = 20,
    network: str | Unset = UNSET,
) -> MarketDataOrderHistoryPage | None:
    """Orders filtered by DEX

    Args:
        dex (str):
        status (str | Unset):
        page (int | Unset):  Default: 0.
        size (int | Unset):  Default: 20.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataOrderHistoryPage
    """

    return sync_detailed(
        dex=dex,
        client=client,
        status=status,
        page=page,
        size=size,
        network=network,
    ).parsed


async def asyncio_detailed(
    dex: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 0,
    size: int | Unset = 20,
    network: str | Unset = UNSET,
) -> Response[MarketDataOrderHistoryPage]:
    """Orders filtered by DEX

    Args:
        dex (str):
        status (str | Unset):
        page (int | Unset):  Default: 0.
        size (int | Unset):  Default: 20.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataOrderHistoryPage]
    """

    kwargs = _get_kwargs(
        dex=dex,
        status=status,
        page=page,
        size=size,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dex: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 0,
    size: int | Unset = 20,
    network: str | Unset = UNSET,
) -> MarketDataOrderHistoryPage | None:
    """Orders filtered by DEX

    Args:
        dex (str):
        status (str | Unset):
        page (int | Unset):  Default: 0.
        size (int | Unset):  Default: 20.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataOrderHistoryPage
    """

    return (
        await asyncio_detailed(
            dex=dex,
            client=client,
            status=status,
            page=page,
            size=size,
            network=network,
        )
    ).parsed
