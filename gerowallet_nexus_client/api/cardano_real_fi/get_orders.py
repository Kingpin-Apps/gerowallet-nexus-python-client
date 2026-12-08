from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_orders_network import GetOrdersNetwork
from ...models.real_fi_order import RealFiOrder
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetOrdersNetwork | Unset = UNSET,
    address: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["address"] = address

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/realfi/orders",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> list[RealFiOrder] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RealFiOrder.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[list[RealFiOrder]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetOrdersNetwork | Unset = UNSET,
    address: str,
) -> Response[list[RealFiOrder]]:
    """A wallet's orders across every status

     Orders settle asynchronously through RealFi's operator, which does NOT auto-cancel. needsAction
    marks the ones whose funds stay put until the owner acts; surface those rather than showing a
    spinner. Unstake rows carry the unlockSlot their claim must be rebuilt from.

    Args:
        network (GetOrdersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[RealFiOrder]]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: GetOrdersNetwork | Unset = UNSET,
    address: str,
) -> list[RealFiOrder] | None:
    """A wallet's orders across every status

     Orders settle asynchronously through RealFi's operator, which does NOT auto-cancel. needsAction
    marks the ones whose funds stay put until the owner acts; surface those rather than showing a
    spinner. Unstake rows carry the unlockSlot their claim must be rebuilt from.

    Args:
        network (GetOrdersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[RealFiOrder]
    """

    return sync_detailed(
        client=client,
        network=network,
        address=address,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetOrdersNetwork | Unset = UNSET,
    address: str,
) -> Response[list[RealFiOrder]]:
    """A wallet's orders across every status

     Orders settle asynchronously through RealFi's operator, which does NOT auto-cancel. needsAction
    marks the ones whose funds stay put until the owner acts; surface those rather than showing a
    spinner. Unstake rows carry the unlockSlot their claim must be rebuilt from.

    Args:
        network (GetOrdersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[RealFiOrder]]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetOrdersNetwork | Unset = UNSET,
    address: str,
) -> list[RealFiOrder] | None:
    """A wallet's orders across every status

     Orders settle asynchronously through RealFi's operator, which does NOT auto-cancel. needsAction
    marks the ones whose funds stay put until the owner acts; surface those rather than showing a
    spinner. Unstake rows carry the unlockSlot their claim must be rebuilt from.

    Args:
        network (GetOrdersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[RealFiOrder]
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            address=address,
        )
    ).parsed
