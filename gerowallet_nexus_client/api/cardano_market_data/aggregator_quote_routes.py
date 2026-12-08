from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.market_data_aggregator_quote_request import MarketDataAggregatorQuoteRequest
from ...models.market_data_aggregator_quote_response import MarketDataAggregatorQuoteResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: MarketDataAggregatorQuoteRequest,
    network: str | Unset = UNSET,
    x_partner_payout_address: str | Unset = UNSET,
    x_partner_fee_bps: int | Unset = UNSET,
    x_partner_api_key_id: str | Unset = UNSET,
    x_partner_fee_fixed_lovelace: int | Unset = UNSET,
    x_partner_max_fee_lovelace: int | Unset = UNSET,
    x_partner_route_policy: str | Unset = UNSET,
    x_gero_fee_bps: int | Unset = UNSET,
    x_gero_fee_fixed_lovelace: int | Unset = UNSET,
    x_gero_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_partner_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_fee_tier_threshold_lovelace: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_partner_payout_address, Unset):
        headers["X-Partner-Payout-Address"] = x_partner_payout_address

    if not isinstance(x_partner_fee_bps, Unset):
        headers["X-Partner-Fee-Bps"] = str(x_partner_fee_bps)

    if not isinstance(x_partner_api_key_id, Unset):
        headers["X-Partner-Api-Key-Id"] = x_partner_api_key_id

    if not isinstance(x_partner_fee_fixed_lovelace, Unset):
        headers["X-Partner-Fee-Fixed-Lovelace"] = str(x_partner_fee_fixed_lovelace)

    if not isinstance(x_partner_max_fee_lovelace, Unset):
        headers["X-Partner-Max-Fee-Lovelace"] = str(x_partner_max_fee_lovelace)

    if not isinstance(x_partner_route_policy, Unset):
        headers["X-Partner-Route-Policy"] = x_partner_route_policy

    if not isinstance(x_gero_fee_bps, Unset):
        headers["X-Gero-Fee-Bps"] = str(x_gero_fee_bps)

    if not isinstance(x_gero_fee_fixed_lovelace, Unset):
        headers["X-Gero-Fee-Fixed-Lovelace"] = str(x_gero_fee_fixed_lovelace)

    if not isinstance(x_gero_fee_fixed_small_lovelace, Unset):
        headers["X-Gero-Fee-Fixed-Small-Lovelace"] = str(x_gero_fee_fixed_small_lovelace)

    if not isinstance(x_partner_fee_fixed_small_lovelace, Unset):
        headers["X-Partner-Fee-Fixed-Small-Lovelace"] = str(x_partner_fee_fixed_small_lovelace)

    if not isinstance(x_fee_tier_threshold_lovelace, Unset):
        headers["X-Fee-Tier-Threshold-Lovelace"] = str(x_fee_tier_threshold_lovelace)

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/aggregator/quote/routes",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MarketDataAggregatorQuoteResponse | None:
    if response.status_code == 200:
        response_200 = MarketDataAggregatorQuoteResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | MarketDataAggregatorQuoteResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataAggregatorQuoteRequest,
    network: str | Unset = UNSET,
    x_partner_payout_address: str | Unset = UNSET,
    x_partner_fee_bps: int | Unset = UNSET,
    x_partner_api_key_id: str | Unset = UNSET,
    x_partner_fee_fixed_lovelace: int | Unset = UNSET,
    x_partner_max_fee_lovelace: int | Unset = UNSET,
    x_partner_route_policy: str | Unset = UNSET,
    x_gero_fee_bps: int | Unset = UNSET,
    x_gero_fee_fixed_lovelace: int | Unset = UNSET,
    x_gero_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_partner_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_fee_tier_threshold_lovelace: int | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataAggregatorQuoteResponse]:
    """All Swap Routes (override)

     Every buildable route for the pair (verified and experimental), sorted by expected output, each
    tagged with a 'verified' flag. Lets the client override the recommended route. Experimental
    (verified=false) routes require allowExperimental=true on /build-tx.

    Args:
        network (str | Unset):
        x_partner_payout_address (str | Unset):
        x_partner_fee_bps (int | Unset):
        x_partner_api_key_id (str | Unset):
        x_partner_fee_fixed_lovelace (int | Unset):
        x_partner_max_fee_lovelace (int | Unset):
        x_partner_route_policy (str | Unset):
        x_gero_fee_bps (int | Unset):
        x_gero_fee_fixed_lovelace (int | Unset):
        x_gero_fee_fixed_small_lovelace (int | Unset):
        x_partner_fee_fixed_small_lovelace (int | Unset):
        x_fee_tier_threshold_lovelace (int | Unset):
        body (MarketDataAggregatorQuoteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataAggregatorQuoteResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
        x_partner_payout_address=x_partner_payout_address,
        x_partner_fee_bps=x_partner_fee_bps,
        x_partner_api_key_id=x_partner_api_key_id,
        x_partner_fee_fixed_lovelace=x_partner_fee_fixed_lovelace,
        x_partner_max_fee_lovelace=x_partner_max_fee_lovelace,
        x_partner_route_policy=x_partner_route_policy,
        x_gero_fee_bps=x_gero_fee_bps,
        x_gero_fee_fixed_lovelace=x_gero_fee_fixed_lovelace,
        x_gero_fee_fixed_small_lovelace=x_gero_fee_fixed_small_lovelace,
        x_partner_fee_fixed_small_lovelace=x_partner_fee_fixed_small_lovelace,
        x_fee_tier_threshold_lovelace=x_fee_tier_threshold_lovelace,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataAggregatorQuoteRequest,
    network: str | Unset = UNSET,
    x_partner_payout_address: str | Unset = UNSET,
    x_partner_fee_bps: int | Unset = UNSET,
    x_partner_api_key_id: str | Unset = UNSET,
    x_partner_fee_fixed_lovelace: int | Unset = UNSET,
    x_partner_max_fee_lovelace: int | Unset = UNSET,
    x_partner_route_policy: str | Unset = UNSET,
    x_gero_fee_bps: int | Unset = UNSET,
    x_gero_fee_fixed_lovelace: int | Unset = UNSET,
    x_gero_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_partner_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_fee_tier_threshold_lovelace: int | Unset = UNSET,
) -> ErrorResponse | MarketDataAggregatorQuoteResponse | None:
    """All Swap Routes (override)

     Every buildable route for the pair (verified and experimental), sorted by expected output, each
    tagged with a 'verified' flag. Lets the client override the recommended route. Experimental
    (verified=false) routes require allowExperimental=true on /build-tx.

    Args:
        network (str | Unset):
        x_partner_payout_address (str | Unset):
        x_partner_fee_bps (int | Unset):
        x_partner_api_key_id (str | Unset):
        x_partner_fee_fixed_lovelace (int | Unset):
        x_partner_max_fee_lovelace (int | Unset):
        x_partner_route_policy (str | Unset):
        x_gero_fee_bps (int | Unset):
        x_gero_fee_fixed_lovelace (int | Unset):
        x_gero_fee_fixed_small_lovelace (int | Unset):
        x_partner_fee_fixed_small_lovelace (int | Unset):
        x_fee_tier_threshold_lovelace (int | Unset):
        body (MarketDataAggregatorQuoteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataAggregatorQuoteResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
        x_partner_payout_address=x_partner_payout_address,
        x_partner_fee_bps=x_partner_fee_bps,
        x_partner_api_key_id=x_partner_api_key_id,
        x_partner_fee_fixed_lovelace=x_partner_fee_fixed_lovelace,
        x_partner_max_fee_lovelace=x_partner_max_fee_lovelace,
        x_partner_route_policy=x_partner_route_policy,
        x_gero_fee_bps=x_gero_fee_bps,
        x_gero_fee_fixed_lovelace=x_gero_fee_fixed_lovelace,
        x_gero_fee_fixed_small_lovelace=x_gero_fee_fixed_small_lovelace,
        x_partner_fee_fixed_small_lovelace=x_partner_fee_fixed_small_lovelace,
        x_fee_tier_threshold_lovelace=x_fee_tier_threshold_lovelace,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataAggregatorQuoteRequest,
    network: str | Unset = UNSET,
    x_partner_payout_address: str | Unset = UNSET,
    x_partner_fee_bps: int | Unset = UNSET,
    x_partner_api_key_id: str | Unset = UNSET,
    x_partner_fee_fixed_lovelace: int | Unset = UNSET,
    x_partner_max_fee_lovelace: int | Unset = UNSET,
    x_partner_route_policy: str | Unset = UNSET,
    x_gero_fee_bps: int | Unset = UNSET,
    x_gero_fee_fixed_lovelace: int | Unset = UNSET,
    x_gero_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_partner_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_fee_tier_threshold_lovelace: int | Unset = UNSET,
) -> Response[ErrorResponse | MarketDataAggregatorQuoteResponse]:
    """All Swap Routes (override)

     Every buildable route for the pair (verified and experimental), sorted by expected output, each
    tagged with a 'verified' flag. Lets the client override the recommended route. Experimental
    (verified=false) routes require allowExperimental=true on /build-tx.

    Args:
        network (str | Unset):
        x_partner_payout_address (str | Unset):
        x_partner_fee_bps (int | Unset):
        x_partner_api_key_id (str | Unset):
        x_partner_fee_fixed_lovelace (int | Unset):
        x_partner_max_fee_lovelace (int | Unset):
        x_partner_route_policy (str | Unset):
        x_gero_fee_bps (int | Unset):
        x_gero_fee_fixed_lovelace (int | Unset):
        x_gero_fee_fixed_small_lovelace (int | Unset):
        x_partner_fee_fixed_small_lovelace (int | Unset):
        x_fee_tier_threshold_lovelace (int | Unset):
        body (MarketDataAggregatorQuoteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MarketDataAggregatorQuoteResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
        x_partner_payout_address=x_partner_payout_address,
        x_partner_fee_bps=x_partner_fee_bps,
        x_partner_api_key_id=x_partner_api_key_id,
        x_partner_fee_fixed_lovelace=x_partner_fee_fixed_lovelace,
        x_partner_max_fee_lovelace=x_partner_max_fee_lovelace,
        x_partner_route_policy=x_partner_route_policy,
        x_gero_fee_bps=x_gero_fee_bps,
        x_gero_fee_fixed_lovelace=x_gero_fee_fixed_lovelace,
        x_gero_fee_fixed_small_lovelace=x_gero_fee_fixed_small_lovelace,
        x_partner_fee_fixed_small_lovelace=x_partner_fee_fixed_small_lovelace,
        x_fee_tier_threshold_lovelace=x_fee_tier_threshold_lovelace,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MarketDataAggregatorQuoteRequest,
    network: str | Unset = UNSET,
    x_partner_payout_address: str | Unset = UNSET,
    x_partner_fee_bps: int | Unset = UNSET,
    x_partner_api_key_id: str | Unset = UNSET,
    x_partner_fee_fixed_lovelace: int | Unset = UNSET,
    x_partner_max_fee_lovelace: int | Unset = UNSET,
    x_partner_route_policy: str | Unset = UNSET,
    x_gero_fee_bps: int | Unset = UNSET,
    x_gero_fee_fixed_lovelace: int | Unset = UNSET,
    x_gero_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_partner_fee_fixed_small_lovelace: int | Unset = UNSET,
    x_fee_tier_threshold_lovelace: int | Unset = UNSET,
) -> ErrorResponse | MarketDataAggregatorQuoteResponse | None:
    """All Swap Routes (override)

     Every buildable route for the pair (verified and experimental), sorted by expected output, each
    tagged with a 'verified' flag. Lets the client override the recommended route. Experimental
    (verified=false) routes require allowExperimental=true on /build-tx.

    Args:
        network (str | Unset):
        x_partner_payout_address (str | Unset):
        x_partner_fee_bps (int | Unset):
        x_partner_api_key_id (str | Unset):
        x_partner_fee_fixed_lovelace (int | Unset):
        x_partner_max_fee_lovelace (int | Unset):
        x_partner_route_policy (str | Unset):
        x_gero_fee_bps (int | Unset):
        x_gero_fee_fixed_lovelace (int | Unset):
        x_gero_fee_fixed_small_lovelace (int | Unset):
        x_partner_fee_fixed_small_lovelace (int | Unset):
        x_fee_tier_threshold_lovelace (int | Unset):
        body (MarketDataAggregatorQuoteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MarketDataAggregatorQuoteResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
            x_partner_payout_address=x_partner_payout_address,
            x_partner_fee_bps=x_partner_fee_bps,
            x_partner_api_key_id=x_partner_api_key_id,
            x_partner_fee_fixed_lovelace=x_partner_fee_fixed_lovelace,
            x_partner_max_fee_lovelace=x_partner_max_fee_lovelace,
            x_partner_route_policy=x_partner_route_policy,
            x_gero_fee_bps=x_gero_fee_bps,
            x_gero_fee_fixed_lovelace=x_gero_fee_fixed_lovelace,
            x_gero_fee_fixed_small_lovelace=x_gero_fee_fixed_small_lovelace,
            x_partner_fee_fixed_small_lovelace=x_partner_fee_fixed_small_lovelace,
            x_fee_tier_threshold_lovelace=x_fee_tier_threshold_lovelace,
        )
    ).parsed
