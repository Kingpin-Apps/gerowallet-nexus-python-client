import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.partner_swaps_response import PartnerSwapsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    updated_since: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_updated_since: str | Unset = UNSET
    if not isinstance(updated_since, Unset):
        json_updated_since = updated_since.isoformat()
    params["updatedSince"] = json_updated_since

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/partner/swaps",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PartnerSwapsResponse | None:
    if response.status_code == 200:
        response_200 = PartnerSwapsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PartnerSwapsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    updated_since: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ErrorResponse | PartnerSwapsResponse]:
    """Your swaps, newest first

     Every swap built through one of your keys, newest first, with its status (BUILT, SUBMITTED,
    CONFIRMED, FAILED, EXPIRED), the pair, the input amount and which key built it. No fee, share or
    revenue figure is ever on this response; your earnings are GET /api/partner/earnings.

    **Live alerts.** Poll every 15 seconds (the response is cacheable for that long) with `updatedSince`
    set to the newest `updatedAt` you have already seen. You get back only the swaps that changed since
    then, in every status. Keep the latest row per `swapId` and react to the ones whose status became
    CONFIRMED (or SUBMITTED, if you want to announce earlier). `swapId` is null while a swap is only
    BUILT, because the wallet has not submitted a transaction yet.

    **Recovering after downtime.** Call with `updatedSince` set to the last `updatedAt` you stored
    before the outage and page through `nextCursor` until it is null. The filter is inclusive, so the
    boundary row is delivered again; that is the same upsert by `swapId` as above. Nothing is lost: a
    swap that changed status while you were down carries the later `updatedAt` and is returned.

    **Browsing history.** Omit `updatedSince` and page with `cursor`. Pages are newest first and
    `nextCursor` walks towards older swaps; it is opaque, pass it back unchanged.

    Times are ISO-8601 instants in UTC. Amounts are integer strings in the input token's base units
    (lovelace for ADA). Callable with a browser session or an ordinary API key; a public partner key is
    refused, because a key that lives in a web page must not enumerate your swaps.

    Args:
        updated_since (datetime.datetime | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PartnerSwapsResponse]
    """

    kwargs = _get_kwargs(
        updated_since=updated_since,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    updated_since: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ErrorResponse | PartnerSwapsResponse | None:
    """Your swaps, newest first

     Every swap built through one of your keys, newest first, with its status (BUILT, SUBMITTED,
    CONFIRMED, FAILED, EXPIRED), the pair, the input amount and which key built it. No fee, share or
    revenue figure is ever on this response; your earnings are GET /api/partner/earnings.

    **Live alerts.** Poll every 15 seconds (the response is cacheable for that long) with `updatedSince`
    set to the newest `updatedAt` you have already seen. You get back only the swaps that changed since
    then, in every status. Keep the latest row per `swapId` and react to the ones whose status became
    CONFIRMED (or SUBMITTED, if you want to announce earlier). `swapId` is null while a swap is only
    BUILT, because the wallet has not submitted a transaction yet.

    **Recovering after downtime.** Call with `updatedSince` set to the last `updatedAt` you stored
    before the outage and page through `nextCursor` until it is null. The filter is inclusive, so the
    boundary row is delivered again; that is the same upsert by `swapId` as above. Nothing is lost: a
    swap that changed status while you were down carries the later `updatedAt` and is returned.

    **Browsing history.** Omit `updatedSince` and page with `cursor`. Pages are newest first and
    `nextCursor` walks towards older swaps; it is opaque, pass it back unchanged.

    Times are ISO-8601 instants in UTC. Amounts are integer strings in the input token's base units
    (lovelace for ADA). Callable with a browser session or an ordinary API key; a public partner key is
    refused, because a key that lives in a web page must not enumerate your swaps.

    Args:
        updated_since (datetime.datetime | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PartnerSwapsResponse
    """

    return sync_detailed(
        client=client,
        updated_since=updated_since,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    updated_since: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ErrorResponse | PartnerSwapsResponse]:
    """Your swaps, newest first

     Every swap built through one of your keys, newest first, with its status (BUILT, SUBMITTED,
    CONFIRMED, FAILED, EXPIRED), the pair, the input amount and which key built it. No fee, share or
    revenue figure is ever on this response; your earnings are GET /api/partner/earnings.

    **Live alerts.** Poll every 15 seconds (the response is cacheable for that long) with `updatedSince`
    set to the newest `updatedAt` you have already seen. You get back only the swaps that changed since
    then, in every status. Keep the latest row per `swapId` and react to the ones whose status became
    CONFIRMED (or SUBMITTED, if you want to announce earlier). `swapId` is null while a swap is only
    BUILT, because the wallet has not submitted a transaction yet.

    **Recovering after downtime.** Call with `updatedSince` set to the last `updatedAt` you stored
    before the outage and page through `nextCursor` until it is null. The filter is inclusive, so the
    boundary row is delivered again; that is the same upsert by `swapId` as above. Nothing is lost: a
    swap that changed status while you were down carries the later `updatedAt` and is returned.

    **Browsing history.** Omit `updatedSince` and page with `cursor`. Pages are newest first and
    `nextCursor` walks towards older swaps; it is opaque, pass it back unchanged.

    Times are ISO-8601 instants in UTC. Amounts are integer strings in the input token's base units
    (lovelace for ADA). Callable with a browser session or an ordinary API key; a public partner key is
    refused, because a key that lives in a web page must not enumerate your swaps.

    Args:
        updated_since (datetime.datetime | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PartnerSwapsResponse]
    """

    kwargs = _get_kwargs(
        updated_since=updated_since,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    updated_since: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ErrorResponse | PartnerSwapsResponse | None:
    """Your swaps, newest first

     Every swap built through one of your keys, newest first, with its status (BUILT, SUBMITTED,
    CONFIRMED, FAILED, EXPIRED), the pair, the input amount and which key built it. No fee, share or
    revenue figure is ever on this response; your earnings are GET /api/partner/earnings.

    **Live alerts.** Poll every 15 seconds (the response is cacheable for that long) with `updatedSince`
    set to the newest `updatedAt` you have already seen. You get back only the swaps that changed since
    then, in every status. Keep the latest row per `swapId` and react to the ones whose status became
    CONFIRMED (or SUBMITTED, if you want to announce earlier). `swapId` is null while a swap is only
    BUILT, because the wallet has not submitted a transaction yet.

    **Recovering after downtime.** Call with `updatedSince` set to the last `updatedAt` you stored
    before the outage and page through `nextCursor` until it is null. The filter is inclusive, so the
    boundary row is delivered again; that is the same upsert by `swapId` as above. Nothing is lost: a
    swap that changed status while you were down carries the later `updatedAt` and is returned.

    **Browsing history.** Omit `updatedSince` and page with `cursor`. Pages are newest first and
    `nextCursor` walks towards older swaps; it is opaque, pass it back unchanged.

    Times are ISO-8601 instants in UTC. Amounts are integer strings in the input token's base units
    (lovelace for ADA). Callable with a browser session or an ordinary API key; a public partner key is
    refused, because a key that lives in a web page must not enumerate your swaps.

    Args:
        updated_since (datetime.datetime | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PartnerSwapsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            updated_since=updated_since,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
