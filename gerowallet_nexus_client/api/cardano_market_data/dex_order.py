from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_dex_order import MarketDataDexOrder
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tx_hash: str,
    output_index: int,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/orders/{tx_hash}/{output_index}".format(
            tx_hash=quote(str(tx_hash), safe=""),
            output_index=quote(str(output_index), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> MarketDataDexOrder | None:
    if response.status_code == 200:
        response_200 = MarketDataDexOrder.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[MarketDataDexOrder]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tx_hash: str,
    output_index: int,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[MarketDataDexOrder]:
    """Order details by tx output

    Args:
        tx_hash (str):
        output_index (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataDexOrder]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        output_index=output_index,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tx_hash: str,
    output_index: int,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> MarketDataDexOrder | None:
    """Order details by tx output

    Args:
        tx_hash (str):
        output_index (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataDexOrder
    """

    return sync_detailed(
        tx_hash=tx_hash,
        output_index=output_index,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    tx_hash: str,
    output_index: int,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[MarketDataDexOrder]:
    """Order details by tx output

    Args:
        tx_hash (str):
        output_index (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketDataDexOrder]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        output_index=output_index,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tx_hash: str,
    output_index: int,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> MarketDataDexOrder | None:
    """Order details by tx output

    Args:
        tx_hash (str):
        output_index (int):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketDataDexOrder
    """

    return (
        await asyncio_detailed(
            tx_hash=tx_hash,
            output_index=output_index,
            client=client,
            network=network,
        )
    ).parsed
