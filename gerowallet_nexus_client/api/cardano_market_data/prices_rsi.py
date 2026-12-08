from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_rsi_entry import MarketDataRsiEntry
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    resolution: str | Unset = "1h",
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resolution"] = resolution

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/prices/rsi",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataRsiEntry] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataRsiEntry.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataRsiEntry]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    resolution: str | Unset = "1h",
    network: str | Unset = UNSET,
) -> Response[list[MarketDataRsiEntry]]:
    """RSI(14) technical indicator

    Args:
        resolution (str | Unset):  Default: '1h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataRsiEntry]]
    """

    kwargs = _get_kwargs(
        resolution=resolution,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    resolution: str | Unset = "1h",
    network: str | Unset = UNSET,
) -> list[MarketDataRsiEntry] | None:
    """RSI(14) technical indicator

    Args:
        resolution (str | Unset):  Default: '1h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataRsiEntry]
    """

    return sync_detailed(
        client=client,
        resolution=resolution,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    resolution: str | Unset = "1h",
    network: str | Unset = UNSET,
) -> Response[list[MarketDataRsiEntry]]:
    """RSI(14) technical indicator

    Args:
        resolution (str | Unset):  Default: '1h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataRsiEntry]]
    """

    kwargs = _get_kwargs(
        resolution=resolution,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    resolution: str | Unset = "1h",
    network: str | Unset = UNSET,
) -> list[MarketDataRsiEntry] | None:
    """RSI(14) technical indicator

    Args:
        resolution (str | Unset):  Default: '1h'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataRsiEntry]
    """

    return (
        await asyncio_detailed(
            client=client,
            resolution=resolution,
            network=network,
        )
    ).parsed
