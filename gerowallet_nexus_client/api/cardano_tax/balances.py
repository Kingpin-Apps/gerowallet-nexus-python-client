from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.tax_balances_response import TaxBalancesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    at: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["at"] = at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/tax/cardano/{stake_address}/balances".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TaxBalancesResponse | None:
    if response.status_code == 200:
        response_200 = TaxBalancesResponse.from_dict(response.json())

        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | TaxBalancesResponse]:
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
    at: str | Unset = UNSET,
) -> Response[ErrorResponse | TaxBalancesResponse]:
    """Balances of one wallet

     What a stake address held at a moment, to check a window client-side: the balance at the window's
    start plus the legs of every event in it (leave out REWARD_WITHDRAWAL, which only moves ADA from the
    reward account into the UTxO set) equals the balance at its end, per unit, counting ADA in the
    reward account. at is an ISO 8601 instant, an ISO date (the end of that day, UTC) or unix seconds;
    the state is after every block at or before it, default now. Amounts are raw units as integer
    strings. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        at (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaxBalancesResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        at=at,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
) -> ErrorResponse | TaxBalancesResponse | None:
    """Balances of one wallet

     What a stake address held at a moment, to check a window client-side: the balance at the window's
    start plus the legs of every event in it (leave out REWARD_WITHDRAWAL, which only moves ADA from the
    reward account into the UTxO set) equals the balance at its end, per unit, counting ADA in the
    reward account. at is an ISO 8601 instant, an ISO date (the end of that day, UTC) or unix seconds;
    the state is after every block at or before it, default now. Amounts are raw units as integer
    strings. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        at (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaxBalancesResponse
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        at=at,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
) -> Response[ErrorResponse | TaxBalancesResponse]:
    """Balances of one wallet

     What a stake address held at a moment, to check a window client-side: the balance at the window's
    start plus the legs of every event in it (leave out REWARD_WITHDRAWAL, which only moves ADA from the
    reward account into the UTxO set) equals the balance at its end, per unit, counting ADA in the
    reward account. at is an ISO 8601 instant, an ISO date (the end of that day, UTC) or unix seconds;
    the state is after every block at or before it, default now. Amounts are raw units as integer
    strings. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        at (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaxBalancesResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        at=at,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    at: str | Unset = UNSET,
) -> ErrorResponse | TaxBalancesResponse | None:
    """Balances of one wallet

     What a stake address held at a moment, to check a window client-side: the balance at the window's
    start plus the legs of every event in it (leave out REWARD_WITHDRAWAL, which only moves ADA from the
    reward account into the UTxO set) equals the balance at its end, per unit, counting ADA in the
    reward account. at is an ISO 8601 instant, an ISO date (the end of that day, UTC) or unix seconds;
    the state is after every block at or before it, default now. Amounts are raw units as integer
    strings. Requires a cardano-mainnet API key.

    Args:
        stake_address (str):
        at (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaxBalancesResponse
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            at=at,
        )
    ).parsed
