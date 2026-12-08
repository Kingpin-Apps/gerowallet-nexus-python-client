from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_liquidity_pool import MarketDataLiquidityPool
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pool_id: str,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/pools/{pool_id}".format(
            pool_id=quote(str(pool_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketDataLiquidityPool | None:
    if response.status_code == 200:
        response_200 = MarketDataLiquidityPool.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketDataLiquidityPool]:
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
    network: str | Unset = UNSET,
) -> Response[MarketDataLiquidityPool]:
    """Specific pool details

    Args:
        pool_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataLiquidityPool]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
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
    network: str | Unset = UNSET,
) -> MarketDataLiquidityPool | None:
    """Specific pool details

    Args:
        pool_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataLiquidityPool
    """

    return sync_detailed(
        pool_id=pool_id,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[MarketDataLiquidityPool]:
    """Specific pool details

    Args:
        pool_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataLiquidityPool]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> MarketDataLiquidityPool | None:
    """Specific pool details

    Args:
        pool_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataLiquidityPool
    """

    return (
        await asyncio_detailed(
            pool_id=pool_id,
            client=client,
            network=network,
        )
    ).parsed
