from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_cancel_network import BuildCancelNetwork
from ...models.cancel import Cancel
from ...models.real_fi_build_response import RealFiBuildResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: Cancel,
    network: BuildCancelNetwork | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/realfi/build/cancel",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> RealFiBuildResponse | None:
    if response.status_code == 200:
        response_200 = RealFiBuildResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[RealFiBuildResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: Cancel,
    network: BuildCancelNetwork | Unset = UNSET,
) -> Response[RealFiBuildResponse]:
    """Build a cancellation for open or stranded orders

     The recovery path for the needsAction statuses in GET /orders. RealFi's operator never auto-cancels,
    so without this an Invalidated or InvalidMinReceived order holds the user's funds indefinitely.

    Args:
        network (BuildCancelNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cancel): Cancel orders and return their funds

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiBuildResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: Cancel,
    network: BuildCancelNetwork | Unset = UNSET,
) -> RealFiBuildResponse | None:
    """Build a cancellation for open or stranded orders

     The recovery path for the needsAction statuses in GET /orders. RealFi's operator never auto-cancels,
    so without this an Invalidated or InvalidMinReceived order holds the user's funds indefinitely.

    Args:
        network (BuildCancelNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cancel): Cancel orders and return their funds

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiBuildResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: Cancel,
    network: BuildCancelNetwork | Unset = UNSET,
) -> Response[RealFiBuildResponse]:
    """Build a cancellation for open or stranded orders

     The recovery path for the needsAction statuses in GET /orders. RealFi's operator never auto-cancels,
    so without this an Invalidated or InvalidMinReceived order holds the user's funds indefinitely.

    Args:
        network (BuildCancelNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cancel): Cancel orders and return their funds

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiBuildResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: Cancel,
    network: BuildCancelNetwork | Unset = UNSET,
) -> RealFiBuildResponse | None:
    """Build a cancellation for open or stranded orders

     The recovery path for the needsAction statuses in GET /orders. RealFi's operator never auto-cancels,
    so without this an Invalidated or InvalidMinReceived order holds the user's funds indefinitely.

    Args:
        network (BuildCancelNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cancel): Cancel orders and return their funds

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiBuildResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
