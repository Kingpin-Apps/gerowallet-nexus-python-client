from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.market_data_aggregator_order_status import MarketDataAggregatorOrderStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tx_hash: str,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/aggregator/status/{tx_hash}".format(
            tx_hash=quote(str(tx_hash), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MarketDataAggregatorOrderStatus | None:
    if response.status_code == 200:
        response_200 = MarketDataAggregatorOrderStatus.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | MarketDataAggregatorOrderStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataAggregatorOrderStatus]:
    """Swap order status

     Order status: PENDING | SUBMITTED | CONFIRMED | FAILED | EXPIRED.

    Args:
        tx_hash (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataAggregatorOrderStatus]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataAggregatorOrderStatus | None:
    """Swap order status

     Order status: PENDING | SUBMITTED | CONFIRMED | FAILED | EXPIRED.

    Args:
        tx_hash (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataAggregatorOrderStatus
    """

    return sync_detailed(
        tx_hash=tx_hash,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataAggregatorOrderStatus]:
    """Swap order status

     Order status: PENDING | SUBMITTED | CONFIRMED | FAILED | EXPIRED.

    Args:
        tx_hash (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataAggregatorOrderStatus]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> ErrorResponse | MarketDataAggregatorOrderStatus | None:
    """Swap order status

     Order status: PENDING | SUBMITTED | CONFIRMED | FAILED | EXPIRED.

    Args:
        tx_hash (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataAggregatorOrderStatus
    """

    return (
        await asyncio_detailed(
            tx_hash=tx_hash,
            client=client,
            network=network,
        )
    ).parsed
