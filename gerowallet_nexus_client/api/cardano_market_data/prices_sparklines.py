from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_sparklines_response import MarketDataSparklinesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    window: str | Unset = "7d",
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["window"] = window

    params["currency"] = currency

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/prices/sparklines",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataSparklinesResponse | None:
    if response.status_code == 200:
        response_200 = MarketDataSparklinesResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataSparklinesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "7d",
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> Response[MarketDataSparklinesResponse]:
    """Token price sparklines

    Args:
        window (str | Unset):  Default: '7d'.
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataSparklinesResponse]
    """

    kwargs = _get_kwargs(
        window=window,
        currency=currency,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "7d",
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> MarketDataSparklinesResponse | None:
    """Token price sparklines

    Args:
        window (str | Unset):  Default: '7d'.
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataSparklinesResponse
    """

    return sync_detailed(
        client=client,
        window=window,
        currency=currency,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "7d",
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> Response[MarketDataSparklinesResponse]:
    """Token price sparklines

    Args:
        window (str | Unset):  Default: '7d'.
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataSparklinesResponse]
    """

    kwargs = _get_kwargs(
        window=window,
        currency=currency,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    window: str | Unset = "7d",
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> MarketDataSparklinesResponse | None:
    """Token price sparklines

    Args:
        window (str | Unset):  Default: '7d'.
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataSparklinesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            window=window,
            currency=currency,
            network=network,
        )
    ).parsed
