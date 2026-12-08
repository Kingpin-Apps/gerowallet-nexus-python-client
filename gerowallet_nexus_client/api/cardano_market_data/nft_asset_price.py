from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    policy_id: str,
    asset_name: str,
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/nft/asset/{policy_id}/{asset_name}/price".format(
            policy_id=quote(str(policy_id), safe=""),
            asset_name=quote(str(asset_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> int | None:
    if response.status_code == 200:
        response_200 = cast(int, response.json())
        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[int]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[int]:
    """Individual NFT last sale price

    Args:
        policy_id (str):
        asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        asset_name=asset_name,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> int | None:
    """Individual NFT last sale price

    Args:
        policy_id (str):
        asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return sync_detailed(
        policy_id=policy_id,
        asset_name=asset_name,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[int]:
    """Individual NFT last sale price

    Args:
        policy_id (str):
        asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        asset_name=asset_name,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> int | None:
    """Individual NFT last sale price

    Args:
        policy_id (str):
        asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return (
        await asyncio_detailed(
            policy_id=policy_id,
            asset_name=asset_name,
            client=client,
            network=network,
        )
    ).parsed
