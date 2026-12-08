from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.multi_wallet_events_response_202 import MultiWalletEventsResponse202
from ...models.tax_events_response import TaxEventsResponse
from ...models.tax_multi_wallet_request import TaxMultiWalletRequest
from ...types import Response


def _get_kwargs(
    *,
    body: TaxMultiWalletRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/tax/cardano/events",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse | None:
    if response.status_code == 200:
        response_200 = TaxEventsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = MultiWalletEventsResponse202.from_dict(response.json())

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
) -> Response[ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TaxMultiWalletRequest,
) -> Response[ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse]:
    """Events of several wallets

     The same page as the single-wallet read, for several stake addresses read as one set (at most 20 by
    default, counted after duplicates are removed). Assets moved between the listed wallets are
    INTERNAL_TRANSFER events, one on each side. Requires a cardano-mainnet API key.

    Args:
        body (TaxMultiWalletRequest): Several wallets read as one set. Transfers between them are
            INTERNAL_TRANSFER events.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: TaxMultiWalletRequest,
) -> ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse | None:
    """Events of several wallets

     The same page as the single-wallet read, for several stake addresses read as one set (at most 20 by
    default, counted after duplicates are removed). Assets moved between the listed wallets are
    INTERNAL_TRANSFER events, one on each side. Requires a cardano-mainnet API key.

    Args:
        body (TaxMultiWalletRequest): Several wallets read as one set. Transfers between them are
            INTERNAL_TRANSFER events.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TaxMultiWalletRequest,
) -> Response[ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse]:
    """Events of several wallets

     The same page as the single-wallet read, for several stake addresses read as one set (at most 20 by
    default, counted after duplicates are removed). Assets moved between the listed wallets are
    INTERNAL_TRANSFER events, one on each side. Requires a cardano-mainnet API key.

    Args:
        body (TaxMultiWalletRequest): Several wallets read as one set. Transfers between them are
            INTERNAL_TRANSFER events.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TaxMultiWalletRequest,
) -> ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse | None:
    """Events of several wallets

     The same page as the single-wallet read, for several stake addresses read as one set (at most 20 by
    default, counted after duplicates are removed). Assets moved between the listed wallets are
    INTERNAL_TRANSFER events, one on each side. Requires a cardano-mainnet API key.

    Args:
        body (TaxMultiWalletRequest): Several wallets read as one set. Transfers between them are
            INTERNAL_TRANSFER events.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MultiWalletEventsResponse202 | TaxEventsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
