from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_nft_collection_stats import MarketDataNftCollectionStats
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    sort: str | Unset = "volume",
    limit: int | Unset = 100,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["sort"] = sort

    params["limit"] = limit

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/nft/collections",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataNftCollectionStats] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataNftCollectionStats.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataNftCollectionStats]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = "volume",
    limit: int | Unset = 100,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataNftCollectionStats]]:
    """List tracked NFT collections

    Args:
        sort (str | Unset):  Default: 'volume'.
        limit (int | Unset):  Default: 100.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataNftCollectionStats]]
    """

    kwargs = _get_kwargs(
        sort=sort,
        limit=limit,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = "volume",
    limit: int | Unset = 100,
    network: str | Unset = UNSET,
) -> list[MarketDataNftCollectionStats] | None:
    """List tracked NFT collections

    Args:
        sort (str | Unset):  Default: 'volume'.
        limit (int | Unset):  Default: 100.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataNftCollectionStats]
    """

    return sync_detailed(
        client=client,
        sort=sort,
        limit=limit,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = "volume",
    limit: int | Unset = 100,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataNftCollectionStats]]:
    """List tracked NFT collections

    Args:
        sort (str | Unset):  Default: 'volume'.
        limit (int | Unset):  Default: 100.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataNftCollectionStats]]
    """

    kwargs = _get_kwargs(
        sort=sort,
        limit=limit,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = "volume",
    limit: int | Unset = 100,
    network: str | Unset = UNSET,
) -> list[MarketDataNftCollectionStats] | None:
    """List tracked NFT collections

    Args:
        sort (str | Unset):  Default: 'volume'.
        limit (int | Unset):  Default: 100.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataNftCollectionStats]
    """

    return (
        await asyncio_detailed(
            client=client,
            sort=sort,
            limit=limit,
            network=network,
        )
    ).parsed
