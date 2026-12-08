from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_swap_history import MarketDataSwapHistory
from ...types import UNSET, Response, Unset


def _get_kwargs(
    policy_id: str,
    asset_name: str,
    *,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/dex/swaps/token/{policy_id}/{asset_name}".format(
            policy_id=quote(str(policy_id), safe=""),
            asset_name=quote(str(asset_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataSwapHistory] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataSwapHistory.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataSwapHistory]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataSwapHistory]]:
    """Token swap history

     A token's latest executed trades, newest first (limit 1 to 200, default 50). Each row carries trader
    attribution, read from its own trader's filled orders: attribution (ATTRIBUTED, PARTIAL or
    UNATTRIBUTED), attributionReason, trader (stakeAddress, paymentCredential, paymentCredentialType,
    address, source, confidence, flags) and, when the order paid out to another wallet, recipient. A
    pool, order, launchpad or DEX contract credential is never returned as a trader: such a row is
    UNATTRIBUTED with reason VENUE_SCRIPT. The four fields are absent when attribution is not available.
    ownerPkh is unchanged and is not always a payment key hash: use trader to link wallets.

    Args:
        policy_id (str):
        asset_name (str):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataSwapHistory]]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        asset_name=asset_name,
        limit=limit,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> list[MarketDataSwapHistory] | None:
    """Token swap history

     A token's latest executed trades, newest first (limit 1 to 200, default 50). Each row carries trader
    attribution, read from its own trader's filled orders: attribution (ATTRIBUTED, PARTIAL or
    UNATTRIBUTED), attributionReason, trader (stakeAddress, paymentCredential, paymentCredentialType,
    address, source, confidence, flags) and, when the order paid out to another wallet, recipient. A
    pool, order, launchpad or DEX contract credential is never returned as a trader: such a row is
    UNATTRIBUTED with reason VENUE_SCRIPT. The four fields are absent when attribution is not available.
    ownerPkh is unchanged and is not always a payment key hash: use trader to link wallets.

    Args:
        policy_id (str):
        asset_name (str):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataSwapHistory]
    """

    return sync_detailed(
        policy_id=policy_id,
        asset_name=asset_name,
        client=client,
        limit=limit,
        network=network,
    ).parsed


async def asyncio_detailed(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> Response[list[MarketDataSwapHistory]]:
    """Token swap history

     A token's latest executed trades, newest first (limit 1 to 200, default 50). Each row carries trader
    attribution, read from its own trader's filled orders: attribution (ATTRIBUTED, PARTIAL or
    UNATTRIBUTED), attributionReason, trader (stakeAddress, paymentCredential, paymentCredentialType,
    address, source, confidence, flags) and, when the order paid out to another wallet, recipient. A
    pool, order, launchpad or DEX contract credential is never returned as a trader: such a row is
    UNATTRIBUTED with reason VENUE_SCRIPT. The four fields are absent when attribution is not available.
    ownerPkh is unchanged and is not always a payment key hash: use trader to link wallets.

    Args:
        policy_id (str):
        asset_name (str):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataSwapHistory]]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        asset_name=asset_name,
        limit=limit,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    policy_id: str,
    asset_name: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    network: str | Unset = UNSET,
) -> list[MarketDataSwapHistory] | None:
    """Token swap history

     A token's latest executed trades, newest first (limit 1 to 200, default 50). Each row carries trader
    attribution, read from its own trader's filled orders: attribution (ATTRIBUTED, PARTIAL or
    UNATTRIBUTED), attributionReason, trader (stakeAddress, paymentCredential, paymentCredentialType,
    address, source, confidence, flags) and, when the order paid out to another wallet, recipient. A
    pool, order, launchpad or DEX contract credential is never returned as a trader: such a row is
    UNATTRIBUTED with reason VENUE_SCRIPT. The four fields are absent when attribution is not available.
    ownerPkh is unchanged and is not always a payment key hash: use trader to link wallets.

    Args:
        policy_id (str):
        asset_name (str):
        limit (int | Unset):  Default: 50.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataSwapHistory]
    """

    return (
        await asyncio_detailed(
            policy_id=policy_id,
            asset_name=asset_name,
            client=client,
            limit=limit,
            network=network,
        )
    ).parsed
