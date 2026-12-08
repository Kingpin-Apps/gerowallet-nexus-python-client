from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_token_price import MarketDataTokenPrice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset_id: str,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/market/prices/{asset_id}/all".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataTokenPrice] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataTokenPrice.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataTokenPrice]]:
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
    network: str | Unset = UNSET,
) -> Response[list[MarketDataTokenPrice]]:
    """Token price across all DEXes

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataTokenPrice]]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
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
    network: str | Unset = UNSET,
) -> list[MarketDataTokenPrice] | None:
    """Token price across all DEXes

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataTokenPrice]
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataTokenPrice]]:
    """Token price across all DEXes

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataTokenPrice]]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> list[MarketDataTokenPrice] | None:
    """Token price across all DEXes

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataTokenPrice]
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            network=network,
        )
    ).parsed
