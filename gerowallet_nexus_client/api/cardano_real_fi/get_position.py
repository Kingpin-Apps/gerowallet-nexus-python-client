from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_position_network import GetPositionNetwork
from ...models.real_fi_position import RealFiPosition
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetPositionNetwork | Unset = UNSET,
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
        "url": "/api/realfi/position",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> RealFiPosition | None:
    if response.status_code == 200:
        response_200 = RealFiPosition.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[RealFiPosition]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetPositionNetwork | Unset = UNSET,
    address: str,
) -> Response[RealFiPosition]:
    """A wallet's staked position

     The sUSDr side only. A wallet with nothing staked comes back with every amount at zero rather than
    empty, so treat a zero totalSUSDr as no position. yieldPercent is yield to date, NOT an APY; RealFi
    exposes no annualised rate.

    Args:
        network (GetPositionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiPosition]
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
    network: GetPositionNetwork | Unset = UNSET,
    address: str,
) -> RealFiPosition | None:
    """A wallet's staked position

     The sUSDr side only. A wallet with nothing staked comes back with every amount at zero rather than
    empty, so treat a zero totalSUSDr as no position. yieldPercent is yield to date, NOT an APY; RealFi
    exposes no annualised rate.

    Args:
        network (GetPositionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiPosition
    """

    return sync_detailed(
        client=client,
        network=network,
        address=address,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetPositionNetwork | Unset = UNSET,
    address: str,
) -> Response[RealFiPosition]:
    """A wallet's staked position

     The sUSDr side only. A wallet with nothing staked comes back with every amount at zero rather than
    empty, so treat a zero totalSUSDr as no position. yieldPercent is yield to date, NOT an APY; RealFi
    exposes no annualised rate.

    Args:
        network (GetPositionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiPosition]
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
    network: GetPositionNetwork | Unset = UNSET,
    address: str,
) -> RealFiPosition | None:
    """A wallet's staked position

     The sUSDr side only. A wallet with nothing staked comes back with every amount at zero rather than
    empty, so treat a zero totalSUSDr as no position. yieldPercent is yield to date, NOT an APY; RealFi
    exposes no annualised rate.

    Args:
        network (GetPositionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiPosition
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            address=address,
        )
    ).parsed
