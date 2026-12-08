from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.partner_self_check_response import PartnerSelfCheckResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    origin: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(origin, Unset):
        headers["Origin"] = origin

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/aggregator/partner/self-check",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PartnerSelfCheckResponse | None:
    if response.status_code == 200:
        response_200 = PartnerSelfCheckResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PartnerSelfCheckResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    origin: str | Unset = UNSET,
) -> Response[ErrorResponse | PartnerSelfCheckResponse]:
    """Diagnose this partner key

     Answers with everything wrong with the key you just presented and this request,
    instead of refusing. Each entry in `problems` carries a stable code, a message
    about your own system and the action that fixes it; an empty `problems` array
    means nothing is wrong.

    Call it with the same key and through the same path your integration uses, so
    the answer describes your real setup. In particular, if you proxy Nexus through
    your own backend, call this through that proxy: a server-proxied embed must
    forward the browser's `Origin` header unchanged, and this is what tells you
    whether yours does.

    The response never returns the origins registered on the key (only how many) and
    never returns the payout address (only whether it is set and payable), because
    in a browser-direct embed the key is readable by anyone who opens your page
    source.

    Args:
        origin (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PartnerSelfCheckResponse]
    """

    kwargs = _get_kwargs(
        origin=origin,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    origin: str | Unset = UNSET,
) -> ErrorResponse | PartnerSelfCheckResponse | None:
    """Diagnose this partner key

     Answers with everything wrong with the key you just presented and this request,
    instead of refusing. Each entry in `problems` carries a stable code, a message
    about your own system and the action that fixes it; an empty `problems` array
    means nothing is wrong.

    Call it with the same key and through the same path your integration uses, so
    the answer describes your real setup. In particular, if you proxy Nexus through
    your own backend, call this through that proxy: a server-proxied embed must
    forward the browser's `Origin` header unchanged, and this is what tells you
    whether yours does.

    The response never returns the origins registered on the key (only how many) and
    never returns the payout address (only whether it is set and payable), because
    in a browser-direct embed the key is readable by anyone who opens your page
    source.

    Args:
        origin (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PartnerSelfCheckResponse
    """

    return sync_detailed(
        client=client,
        origin=origin,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    origin: str | Unset = UNSET,
) -> Response[ErrorResponse | PartnerSelfCheckResponse]:
    """Diagnose this partner key

     Answers with everything wrong with the key you just presented and this request,
    instead of refusing. Each entry in `problems` carries a stable code, a message
    about your own system and the action that fixes it; an empty `problems` array
    means nothing is wrong.

    Call it with the same key and through the same path your integration uses, so
    the answer describes your real setup. In particular, if you proxy Nexus through
    your own backend, call this through that proxy: a server-proxied embed must
    forward the browser's `Origin` header unchanged, and this is what tells you
    whether yours does.

    The response never returns the origins registered on the key (only how many) and
    never returns the payout address (only whether it is set and payable), because
    in a browser-direct embed the key is readable by anyone who opens your page
    source.

    Args:
        origin (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PartnerSelfCheckResponse]
    """

    kwargs = _get_kwargs(
        origin=origin,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    origin: str | Unset = UNSET,
) -> ErrorResponse | PartnerSelfCheckResponse | None:
    """Diagnose this partner key

     Answers with everything wrong with the key you just presented and this request,
    instead of refusing. Each entry in `problems` carries a stable code, a message
    about your own system and the action that fixes it; an empty `problems` array
    means nothing is wrong.

    Call it with the same key and through the same path your integration uses, so
    the answer describes your real setup. In particular, if you proxy Nexus through
    your own backend, call this through that proxy: a server-proxied embed must
    forward the browser's `Origin` header unchanged, and this is what tells you
    whether yours does.

    The response never returns the origins registered on the key (only how many) and
    never returns the payout address (only whether it is set and payable), because
    in a browser-direct embed the key is readable by anyone who opens your page
    source.

    Args:
        origin (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PartnerSelfCheckResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            origin=origin,
        )
    ).parsed
