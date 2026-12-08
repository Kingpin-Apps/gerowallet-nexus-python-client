from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_liquidity_pool import MarketDataLiquidityPool
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    token_a_policy_id: str,
    token_a_asset_name: str,
    token_b_policy_id: str,
    token_b_asset_name: str,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["tokenAPolicyId"] = token_a_policy_id

    params["tokenAAssetName"] = token_a_asset_name

    params["tokenBPolicyId"] = token_b_policy_id

    params["tokenBAssetName"] = token_b_asset_name

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/pools/pair",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataLiquidityPool] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataLiquidityPool.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataLiquidityPool]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    token_a_policy_id: str,
    token_a_asset_name: str,
    token_b_policy_id: str,
    token_b_asset_name: str,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataLiquidityPool]]:
    """Pools for a token pair

    Args:
        token_a_policy_id (str):
        token_a_asset_name (str):
        token_b_policy_id (str):
        token_b_asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataLiquidityPool]]
    """

    kwargs = _get_kwargs(
        token_a_policy_id=token_a_policy_id,
        token_a_asset_name=token_a_asset_name,
        token_b_policy_id=token_b_policy_id,
        token_b_asset_name=token_b_asset_name,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    token_a_policy_id: str,
    token_a_asset_name: str,
    token_b_policy_id: str,
    token_b_asset_name: str,
    network: str | Unset = UNSET,
) -> list[MarketDataLiquidityPool] | None:
    """Pools for a token pair

    Args:
        token_a_policy_id (str):
        token_a_asset_name (str):
        token_b_policy_id (str):
        token_b_asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataLiquidityPool]
    """

    return sync_detailed(
        client=client,
        token_a_policy_id=token_a_policy_id,
        token_a_asset_name=token_a_asset_name,
        token_b_policy_id=token_b_policy_id,
        token_b_asset_name=token_b_asset_name,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    token_a_policy_id: str,
    token_a_asset_name: str,
    token_b_policy_id: str,
    token_b_asset_name: str,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataLiquidityPool]]:
    """Pools for a token pair

    Args:
        token_a_policy_id (str):
        token_a_asset_name (str):
        token_b_policy_id (str):
        token_b_asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataLiquidityPool]]
    """

    kwargs = _get_kwargs(
        token_a_policy_id=token_a_policy_id,
        token_a_asset_name=token_a_asset_name,
        token_b_policy_id=token_b_policy_id,
        token_b_asset_name=token_b_asset_name,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    token_a_policy_id: str,
    token_a_asset_name: str,
    token_b_policy_id: str,
    token_b_asset_name: str,
    network: str | Unset = UNSET,
) -> list[MarketDataLiquidityPool] | None:
    """Pools for a token pair

    Args:
        token_a_policy_id (str):
        token_a_asset_name (str):
        token_b_policy_id (str):
        token_b_asset_name (str):
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataLiquidityPool]
    """

    return (
        await asyncio_detailed(
            client=client,
            token_a_policy_id=token_a_policy_id,
            token_a_asset_name=token_a_asset_name,
            token_b_policy_id=token_b_policy_id,
            token_b_asset_name=token_b_asset_name,
            network=network,
        )
    ).parsed
