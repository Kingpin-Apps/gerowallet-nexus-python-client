from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_token_metadata_response_200 import MarketTokenMetadataResponse200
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
        "url": "/api/market/tokens/{asset_id}/metadata".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MarketTokenMetadataResponse200 | None:
    if response.status_code == 200:
        response_200 = MarketTokenMetadataResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MarketTokenMetadataResponse200]:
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
) -> Response[MarketTokenMetadataResponse200]:
    """Token metadata

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketTokenMetadataResponse200]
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
) -> MarketTokenMetadataResponse200 | None:
    """Token metadata

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketTokenMetadataResponse200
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
) -> Response[MarketTokenMetadataResponse200]:
    """Token metadata

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketTokenMetadataResponse200]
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
) -> MarketTokenMetadataResponse200 | None:
    """Token metadata

    Args:
        asset_id (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketTokenMetadataResponse200
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            network=network,
        )
    ).parsed
