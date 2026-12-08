from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.offer_list_dto import OfferListDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    *,
    gives: str | Unset = UNSET,
    wants: str | Unset = UNSET,
    status: str | Unset = "live",
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["gives"] = gives

    params["wants"] = wants

    params["status"] = status

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/swap-offers".format(
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> OfferListDto | None:
    if response.status_code == 200:
        response_200 = OfferListDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[OfferListDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    gives: str | Unset = UNSET,
    wants: str | Unset = UNSET,
    status: str | Unset = "live",
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[OfferListDto]:
    """List swap offers

     MIP-0006 OffchainOfferPayload list with the offer string, newest first. gives and wants filter by
    token type; status live (default), expired, consumed or all; cursor from nextCursor.

    Args:
        network (str):
        gives (str | Unset):
        wants (str | Unset):
        status (str | Unset):  Default: 'live'.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OfferListDto]
    """

    kwargs = _get_kwargs(
        network=network,
        gives=gives,
        wants=wants,
        status=status,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    gives: str | Unset = UNSET,
    wants: str | Unset = UNSET,
    status: str | Unset = "live",
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> OfferListDto | None:
    """List swap offers

     MIP-0006 OffchainOfferPayload list with the offer string, newest first. gives and wants filter by
    token type; status live (default), expired, consumed or all; cursor from nextCursor.

    Args:
        network (str):
        gives (str | Unset):
        wants (str | Unset):
        status (str | Unset):  Default: 'live'.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OfferListDto
    """

    return sync_detailed(
        network=network,
        client=client,
        gives=gives,
        wants=wants,
        status=status,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    gives: str | Unset = UNSET,
    wants: str | Unset = UNSET,
    status: str | Unset = "live",
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[OfferListDto]:
    """List swap offers

     MIP-0006 OffchainOfferPayload list with the offer string, newest first. gives and wants filter by
    token type; status live (default), expired, consumed or all; cursor from nextCursor.

    Args:
        network (str):
        gives (str | Unset):
        wants (str | Unset):
        status (str | Unset):  Default: 'live'.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OfferListDto]
    """

    kwargs = _get_kwargs(
        network=network,
        gives=gives,
        wants=wants,
        status=status,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    gives: str | Unset = UNSET,
    wants: str | Unset = UNSET,
    status: str | Unset = "live",
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> OfferListDto | None:
    """List swap offers

     MIP-0006 OffchainOfferPayload list with the offer string, newest first. gives and wants filter by
    token type; status live (default), expired, consumed or all; cursor from nextCursor.

    Args:
        network (str):
        gives (str | Unset):
        wants (str | Unset):
        status (str | Unset):  Default: 'live'.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OfferListDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            gives=gives,
            wants=wants,
            status=status,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
