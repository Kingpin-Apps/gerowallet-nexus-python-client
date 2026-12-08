from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.aggregator_tokens_response_200_item import AggregatorTokensResponse200Item
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/aggregator/tokens",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[AggregatorTokensResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AggregatorTokensResponse200Item.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[ErrorResponse | list[AggregatorTokensResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | list[AggregatorTokensResponse200Item]]:
    """Routable aggregator tokens

     Tokens with at least one routable liquidity pool. Each row carries a boolean `verified` and may
    carry a string `source`, with the same meaning as on the market price rows: absent for ordinary
    chain-indexed tokens, `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` for a launchpad token that graduated
    to an on-chain pool. A launchpad token always has `verified` set to `false` because it is not in the
    Cardano token registry (CIP-26); that says nothing about its price or its pool.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AggregatorTokensResponse200Item]]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> ErrorResponse | list[AggregatorTokensResponse200Item] | None:
    """Routable aggregator tokens

     Tokens with at least one routable liquidity pool. Each row carries a boolean `verified` and may
    carry a string `source`, with the same meaning as on the market price rows: absent for ordinary
    chain-indexed tokens, `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` for a launchpad token that graduated
    to an on-chain pool. A launchpad token always has `verified` set to `false` because it is not in the
    Cardano token registry (CIP-26); that says nothing about its price or its pool.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AggregatorTokensResponse200Item]
    """

    return sync_detailed(
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> Response[ErrorResponse | list[AggregatorTokensResponse200Item]]:
    """Routable aggregator tokens

     Tokens with at least one routable liquidity pool. Each row carries a boolean `verified` and may
    carry a string `source`, with the same meaning as on the market price rows: absent for ordinary
    chain-indexed tokens, `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` for a launchpad token that graduated
    to an on-chain pool. A launchpad token always has `verified` set to `false` because it is not in the
    Cardano token registry (CIP-26); that says nothing about its price or its pool.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AggregatorTokensResponse200Item]]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: str | Unset = UNSET,
) -> ErrorResponse | list[AggregatorTokensResponse200Item] | None:
    """Routable aggregator tokens

     Tokens with at least one routable liquidity pool. Each row carries a boolean `verified` and may
    carry a string `source`, with the same meaning as on the market price rows: absent for ordinary
    chain-indexed tokens, `SNEKFUN_GRADUATE` or `SOLADA_GRADUATE` for a launchpad token that graduated
    to an on-chain pool. A launchpad token always has `verified` set to `false` because it is not in the
    Cardano token registry (CIP-26); that says nothing about its price or its pool.

    Args:
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AggregatorTokensResponse200Item]
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
        )
    ).parsed
