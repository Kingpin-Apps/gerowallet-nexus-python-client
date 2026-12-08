from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_swap_history import MarketDataSwapHistory
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 200,
    dex: str | Unset = UNSET,
    status: str | Unset = UNSET,
    min_ada: float | Unset = UNSET,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["dex"] = dex

    params["status"] = status

    params["minAda"] = min_ada

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/swaps/recent",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataSwapHistory] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataSwapHistory.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataSwapHistory]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 200,
    dex: str | Unset = UNSET,
    status: str | Unset = UNSET,
    min_ada: float | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataSwapHistory]]:
    """Recent global swaps

     The latest executed trades across every token and DEX, newest first (limit 1 to 500, default 200).
    dex keeps one DEX; status=LIMIT, PENDING or CANCELLED lists order lifecycle rows instead of trades.
    minAda keeps only rows of at least that many ADA from the last 7 days: a whale-trade feed, or with
    status=PENDING the large orders waiting on-chain.

    Args:
        limit (int | Unset):  Default: 200.
        dex (str | Unset):
        status (str | Unset):
        min_ada (float | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataSwapHistory]]
    """

    kwargs = _get_kwargs(
        limit=limit,
        dex=dex,
        status=status,
        min_ada=min_ada,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 200,
    dex: str | Unset = UNSET,
    status: str | Unset = UNSET,
    min_ada: float | Unset = UNSET,
    network: str | Unset = UNSET,
) -> list[MarketDataSwapHistory] | None:
    """Recent global swaps

     The latest executed trades across every token and DEX, newest first (limit 1 to 500, default 200).
    dex keeps one DEX; status=LIMIT, PENDING or CANCELLED lists order lifecycle rows instead of trades.
    minAda keeps only rows of at least that many ADA from the last 7 days: a whale-trade feed, or with
    status=PENDING the large orders waiting on-chain.

    Args:
        limit (int | Unset):  Default: 200.
        dex (str | Unset):
        status (str | Unset):
        min_ada (float | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataSwapHistory]
    """

    return sync_detailed(
        client=client,
        limit=limit,
        dex=dex,
        status=status,
        min_ada=min_ada,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 200,
    dex: str | Unset = UNSET,
    status: str | Unset = UNSET,
    min_ada: float | Unset = UNSET,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataSwapHistory]]:
    """Recent global swaps

     The latest executed trades across every token and DEX, newest first (limit 1 to 500, default 200).
    dex keeps one DEX; status=LIMIT, PENDING or CANCELLED lists order lifecycle rows instead of trades.
    minAda keeps only rows of at least that many ADA from the last 7 days: a whale-trade feed, or with
    status=PENDING the large orders waiting on-chain.

    Args:
        limit (int | Unset):  Default: 200.
        dex (str | Unset):
        status (str | Unset):
        min_ada (float | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataSwapHistory]]
    """

    kwargs = _get_kwargs(
        limit=limit,
        dex=dex,
        status=status,
        min_ada=min_ada,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 200,
    dex: str | Unset = UNSET,
    status: str | Unset = UNSET,
    min_ada: float | Unset = UNSET,
    network: str | Unset = UNSET,
) -> list[MarketDataSwapHistory] | None:
    """Recent global swaps

     The latest executed trades across every token and DEX, newest first (limit 1 to 500, default 200).
    dex keeps one DEX; status=LIMIT, PENDING or CANCELLED lists order lifecycle rows instead of trades.
    minAda keeps only rows of at least that many ADA from the last 7 days: a whale-trade feed, or with
    status=PENDING the large orders waiting on-chain.

    Args:
        limit (int | Unset):  Default: 200.
        dex (str | Unset):
        status (str | Unset):
        min_ada (float | Unset):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataSwapHistory]
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            dex=dex,
            status=status,
            min_ada=min_ada,
            network=network,
        )
    ).parsed
