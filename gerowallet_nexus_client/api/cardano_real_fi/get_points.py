from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_points_network import GetPointsNetwork
from ...models.real_fi_points import RealFiPoints
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetPointsNetwork | Unset = UNSET,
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
        "url": "/api/realfi/points",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> RealFiPoints | None:
    if response.status_code == 200:
        response_200 = RealFiPoints.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[RealFiPoints]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetPointsNetwork | Unset = UNSET,
    address: str,
) -> Response[RealFiPoints]:
    """A wallet's points balance

     Every field is null when the wallet has no points record yet, which is NOT the same as a zero
    balance — clients should render the two differently. multiplier is RealFi's day_multiplier.

    Args:
        network (GetPointsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiPoints]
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
    network: GetPointsNetwork | Unset = UNSET,
    address: str,
) -> RealFiPoints | None:
    """A wallet's points balance

     Every field is null when the wallet has no points record yet, which is NOT the same as a zero
    balance — clients should render the two differently. multiplier is RealFi's day_multiplier.

    Args:
        network (GetPointsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiPoints
    """

    return sync_detailed(
        client=client,
        network=network,
        address=address,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetPointsNetwork | Unset = UNSET,
    address: str,
) -> Response[RealFiPoints]:
    """A wallet's points balance

     Every field is null when the wallet has no points record yet, which is NOT the same as a zero
    balance — clients should render the two differently. multiplier is RealFi's day_multiplier.

    Args:
        network (GetPointsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiPoints]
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
    network: GetPointsNetwork | Unset = UNSET,
    address: str,
) -> RealFiPoints | None:
    """A wallet's points balance

     Every field is null when the wallet has no points record yet, which is NOT the same as a zero
    balance — clients should render the two differently. multiplier is RealFi's day_multiplier.

    Args:
        network (GetPointsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiPoints
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            address=address,
        )
    ).parsed
