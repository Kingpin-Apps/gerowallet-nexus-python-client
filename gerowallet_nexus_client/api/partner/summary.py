from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.partner_swap_summary_response import PartnerSwapSummaryResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/partner/swaps/summary",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PartnerSwapSummaryResponse | None:
    if response.status_code == 200:
        response_200 = PartnerSwapSummaryResponse.from_dict(response.json())

        return response_200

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
) -> Response[ErrorResponse | PartnerSwapSummaryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | PartnerSwapSummaryResponse]:
    """Your swap counter

     How many swaps were built, submitted and confirmed through the key that authenticates this call in
    the last 24 hours, 7 days and 30 days, and the ADA volume that moved. Counts only: no amount per
    swap, no transaction hash, no wallet, no fee, share or revenue figure. That is why, unlike every
    other /api/partner endpoint, this one also answers to a PUBLIC partner key from a registered origin,
    so a live counter can run in your page with the same key the widget uses.

    Called with an API key (public partner or ordinary), the figures are that key's alone. Called over a
    Nexus dashboard session, they cover all of your personal keys.

    Windows nest and are bucketed by build time: 24h is a rolling window ending now; 7d and 30d are
    whole UTC calendar days ending today, so 7d spans between six and seven days. `submitted` means a
    transaction hash exists, whatever happened afterwards. `volumeOrders` below `confirmed` means the
    ADA volume covers only that fraction of the swaps, because the engine did not record an ADA notional
    on the rest.

    Poll every 15 seconds at most; the response is cacheable for that long and the server answers from
    the same reading inside it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PartnerSwapSummaryResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | PartnerSwapSummaryResponse | None:
    """Your swap counter

     How many swaps were built, submitted and confirmed through the key that authenticates this call in
    the last 24 hours, 7 days and 30 days, and the ADA volume that moved. Counts only: no amount per
    swap, no transaction hash, no wallet, no fee, share or revenue figure. That is why, unlike every
    other /api/partner endpoint, this one also answers to a PUBLIC partner key from a registered origin,
    so a live counter can run in your page with the same key the widget uses.

    Called with an API key (public partner or ordinary), the figures are that key's alone. Called over a
    Nexus dashboard session, they cover all of your personal keys.

    Windows nest and are bucketed by build time: 24h is a rolling window ending now; 7d and 30d are
    whole UTC calendar days ending today, so 7d spans between six and seven days. `submitted` means a
    transaction hash exists, whatever happened afterwards. `volumeOrders` below `confirmed` means the
    ADA volume covers only that fraction of the swaps, because the engine did not record an ADA notional
    on the rest.

    Poll every 15 seconds at most; the response is cacheable for that long and the server answers from
    the same reading inside it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PartnerSwapSummaryResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | PartnerSwapSummaryResponse]:
    """Your swap counter

     How many swaps were built, submitted and confirmed through the key that authenticates this call in
    the last 24 hours, 7 days and 30 days, and the ADA volume that moved. Counts only: no amount per
    swap, no transaction hash, no wallet, no fee, share or revenue figure. That is why, unlike every
    other /api/partner endpoint, this one also answers to a PUBLIC partner key from a registered origin,
    so a live counter can run in your page with the same key the widget uses.

    Called with an API key (public partner or ordinary), the figures are that key's alone. Called over a
    Nexus dashboard session, they cover all of your personal keys.

    Windows nest and are bucketed by build time: 24h is a rolling window ending now; 7d and 30d are
    whole UTC calendar days ending today, so 7d spans between six and seven days. `submitted` means a
    transaction hash exists, whatever happened afterwards. `volumeOrders` below `confirmed` means the
    ADA volume covers only that fraction of the swaps, because the engine did not record an ADA notional
    on the rest.

    Poll every 15 seconds at most; the response is cacheable for that long and the server answers from
    the same reading inside it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PartnerSwapSummaryResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | PartnerSwapSummaryResponse | None:
    """Your swap counter

     How many swaps were built, submitted and confirmed through the key that authenticates this call in
    the last 24 hours, 7 days and 30 days, and the ADA volume that moved. Counts only: no amount per
    swap, no transaction hash, no wallet, no fee, share or revenue figure. That is why, unlike every
    other /api/partner endpoint, this one also answers to a PUBLIC partner key from a registered origin,
    so a live counter can run in your page with the same key the widget uses.

    Called with an API key (public partner or ordinary), the figures are that key's alone. Called over a
    Nexus dashboard session, they cover all of your personal keys.

    Windows nest and are bucketed by build time: 24h is a rolling window ending now; 7d and 30d are
    whole UTC calendar days ending today, so 7d spans between six and seven days. `submitted` means a
    transaction hash exists, whatever happened afterwards. `volumeOrders` below `confirmed` means the
    ADA volume covers only that fraction of the swaps, because the engine did not record an ADA notional
    on the rest.

    Poll every 15 seconds at most; the response is cacheable for that long and the server answers from
    the same reading inside it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PartnerSwapSummaryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
