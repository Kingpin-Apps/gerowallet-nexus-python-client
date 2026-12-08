from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_token_balance import PageTokenBalance
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    address: str,
    *,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/evm/{network}/accounts/{address}/tokens".format(
            network=quote(str(network), safe=""),
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> PageTokenBalance | None:
    if response.status_code == 200:
        response_200 = PageTokenBalance.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[PageTokenBalance]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> Response[PageTokenBalance]:
    """ERC-20 balances

     Non-zero ERC-20 balances with token metadata, paged by an opaque cursor.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageTokenBalance]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> PageTokenBalance | None:
    """ERC-20 balances

     Non-zero ERC-20 balances with token metadata, paged by an opaque cursor.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageTokenBalance
    """

    return sync_detailed(
        network=network,
        address=address,
        client=client,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> Response[PageTokenBalance]:
    """ERC-20 balances

     Non-zero ERC-20 balances with token metadata, paged by an opaque cursor.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageTokenBalance]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> PageTokenBalance | None:
    """ERC-20 balances

     Non-zero ERC-20 balances with token metadata, paged by an opaque cursor.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageTokenBalance
    """

    return (
        await asyncio_detailed(
            network=network,
            address=address,
            client=client,
            cursor=cursor,
        )
    ).parsed
