from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_history_item import PageHistoryItem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    address: str,
    *,
    cursor: str | Unset = UNSET,
    from_block: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["fromBlock"] = from_block

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/evm/{network}/accounts/{address}/transactions".format(
            network=quote(str(network), safe=""),
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> PageHistoryItem | None:
    if response.status_code == 200:
        response_200 = PageHistoryItem.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[PageHistoryItem]:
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
    from_block: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[PageHistoryItem]:
    """Transaction history

     Newest first: native and ERC-20 activity with decoded transfers and the address's approvals.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):
        from_block (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageHistoryItem]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        cursor=cursor,
        from_block=from_block,
        limit=limit,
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
    from_block: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> PageHistoryItem | None:
    """Transaction history

     Newest first: native and ERC-20 activity with decoded transfers and the address's approvals.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):
        from_block (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageHistoryItem
    """

    return sync_detailed(
        network=network,
        address=address,
        client=client,
        cursor=cursor,
        from_block=from_block,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    from_block: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[PageHistoryItem]:
    """Transaction history

     Newest first: native and ERC-20 activity with decoded transfers and the address's approvals.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):
        from_block (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageHistoryItem]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        cursor=cursor,
        from_block=from_block,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    from_block: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> PageHistoryItem | None:
    """Transaction history

     Newest first: native and ERC-20 activity with decoded transfers and the address's approvals.

    Args:
        network (str):
        address (str):
        cursor (str | Unset):
        from_block (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageHistoryItem
    """

    return (
        await asyncio_detailed(
            network=network,
            address=address,
            client=client,
            cursor=cursor,
            from_block=from_block,
            limit=limit,
        )
    ).parsed
