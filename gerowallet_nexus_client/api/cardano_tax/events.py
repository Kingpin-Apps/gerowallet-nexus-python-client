from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.events_response_202 import EventsResponse202
from ...models.tax_events_response import TaxEventsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    country: str | Unset = UNSET,
    tax_year: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    format_: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["country"] = country

    params["taxYear"] = tax_year

    params["from"] = from_

    params["to"] = to

    params["currency"] = currency

    params["timezone"] = timezone

    params["cursor"] = cursor

    params["limit"] = limit

    params["format"] = format_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/tax/cardano/{stake_address}/events".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | EventsResponse202 | TaxEventsResponse | None:
    if response.status_code == 200:
        response_200 = TaxEventsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = EventsResponse202.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | EventsResponse202 | TaxEventsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    country: str | Unset = UNSET,
    tax_year: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    format_: str | Unset = UNSET,
) -> Response[ErrorResponse | EventsResponse202 | TaxEventsResponse]:
    """Events of one wallet

     One page of a stake address's events in chain order. A transaction can produce several events (fee,
    deposit or refund, withdrawal, then the main event); staking rewards are dated at the start of the
    epoch they became spendable. Each leg carries its value in ADA and in the requested currency, or
    null when no price exists. Page by passing nextCursor (also sent as the X-Next-Cursor header) back
    as cursor until it is absent. A window ends about 15 minutes before now at the latest, where the
    chain is settled; window.toExclusive (also sent as the X-Window-End header) is the end used, the
    same on every page, and where a later read can start. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        country (str | Unset):
        tax_year (int | Unset):
        from_ (str | Unset):
        to (str | Unset):
        currency (str | Unset):
        timezone (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        format_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | EventsResponse202 | TaxEventsResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        country=country,
        tax_year=tax_year,
        from_=from_,
        to=to,
        currency=currency,
        timezone=timezone,
        cursor=cursor,
        limit=limit,
        format_=format_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    country: str | Unset = UNSET,
    tax_year: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    format_: str | Unset = UNSET,
) -> ErrorResponse | EventsResponse202 | TaxEventsResponse | None:
    """Events of one wallet

     One page of a stake address's events in chain order. A transaction can produce several events (fee,
    deposit or refund, withdrawal, then the main event); staking rewards are dated at the start of the
    epoch they became spendable. Each leg carries its value in ADA and in the requested currency, or
    null when no price exists. Page by passing nextCursor (also sent as the X-Next-Cursor header) back
    as cursor until it is absent. A window ends about 15 minutes before now at the latest, where the
    chain is settled; window.toExclusive (also sent as the X-Window-End header) is the end used, the
    same on every page, and where a later read can start. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        country (str | Unset):
        tax_year (int | Unset):
        from_ (str | Unset):
        to (str | Unset):
        currency (str | Unset):
        timezone (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        format_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | EventsResponse202 | TaxEventsResponse
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        country=country,
        tax_year=tax_year,
        from_=from_,
        to=to,
        currency=currency,
        timezone=timezone,
        cursor=cursor,
        limit=limit,
        format_=format_,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    country: str | Unset = UNSET,
    tax_year: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    format_: str | Unset = UNSET,
) -> Response[ErrorResponse | EventsResponse202 | TaxEventsResponse]:
    """Events of one wallet

     One page of a stake address's events in chain order. A transaction can produce several events (fee,
    deposit or refund, withdrawal, then the main event); staking rewards are dated at the start of the
    epoch they became spendable. Each leg carries its value in ADA and in the requested currency, or
    null when no price exists. Page by passing nextCursor (also sent as the X-Next-Cursor header) back
    as cursor until it is absent. A window ends about 15 minutes before now at the latest, where the
    chain is settled; window.toExclusive (also sent as the X-Window-End header) is the end used, the
    same on every page, and where a later read can start. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        country (str | Unset):
        tax_year (int | Unset):
        from_ (str | Unset):
        to (str | Unset):
        currency (str | Unset):
        timezone (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        format_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | EventsResponse202 | TaxEventsResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        country=country,
        tax_year=tax_year,
        from_=from_,
        to=to,
        currency=currency,
        timezone=timezone,
        cursor=cursor,
        limit=limit,
        format_=format_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    country: str | Unset = UNSET,
    tax_year: int | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    format_: str | Unset = UNSET,
) -> ErrorResponse | EventsResponse202 | TaxEventsResponse | None:
    """Events of one wallet

     One page of a stake address's events in chain order. A transaction can produce several events (fee,
    deposit or refund, withdrawal, then the main event); staking rewards are dated at the start of the
    epoch they became spendable. Each leg carries its value in ADA and in the requested currency, or
    null when no price exists. Page by passing nextCursor (also sent as the X-Next-Cursor header) back
    as cursor until it is absent. A window ends about 15 minutes before now at the latest, where the
    chain is settled; window.toExclusive (also sent as the X-Window-End header) is the end used, the
    same on every page, and where a later read can start. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        country (str | Unset):
        tax_year (int | Unset):
        from_ (str | Unset):
        to (str | Unset):
        currency (str | Unset):
        timezone (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        format_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | EventsResponse202 | TaxEventsResponse
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            country=country,
            tax_year=tax_year,
            from_=from_,
            to=to,
            currency=currency,
            timezone=timezone,
            cursor=cursor,
            limit=limit,
            format_=format_,
        )
    ).parsed
