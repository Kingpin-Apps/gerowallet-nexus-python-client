from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_swap_quote import MarketDataSwapQuote
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    pool_id: str,
    amount_in: int,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["poolId"] = pool_id

    params["amountIn"] = amount_in

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/quote/buy",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> MarketDataSwapQuote | None:
    if response.status_code == 200:
        response_200 = MarketDataSwapQuote.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataSwapQuote]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    pool_id: str,
    amount_in: int,
    network: str | Unset = UNSET,
) -> Response[MarketDataSwapQuote]:
    """Token amount for an ADA purchase

    Args:
        pool_id (str):
        amount_in (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataSwapQuote]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        amount_in=amount_in,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    pool_id: str,
    amount_in: int,
    network: str | Unset = UNSET,
) -> MarketDataSwapQuote | None:
    """Token amount for an ADA purchase

    Args:
        pool_id (str):
        amount_in (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataSwapQuote
    """

    return sync_detailed(
        client=client,
        pool_id=pool_id,
        amount_in=amount_in,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    pool_id: str,
    amount_in: int,
    network: str | Unset = UNSET,
) -> Response[MarketDataSwapQuote]:
    """Token amount for an ADA purchase

    Args:
        pool_id (str):
        amount_in (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataSwapQuote]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        amount_in=amount_in,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    pool_id: str,
    amount_in: int,
    network: str | Unset = UNSET,
) -> MarketDataSwapQuote | None:
    """Token amount for an ADA purchase

    Args:
        pool_id (str):
        amount_in (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataSwapQuote
    """

    return (
        await asyncio_detailed(
            client=client,
            pool_id=pool_id,
            amount_in=amount_in,
            network=network,
        )
    ).parsed
