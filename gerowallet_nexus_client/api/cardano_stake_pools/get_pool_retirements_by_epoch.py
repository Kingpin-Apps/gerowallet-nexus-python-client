from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_pool_retirements_by_epoch_network import GetPoolRetirementsByEpochNetwork
from ...models.pool_retirement import PoolRetirement
from ...types import UNSET, Response, Unset


def _get_kwargs(
    epoch: int,
    *,
    network: GetPoolRetirementsByEpochNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/pools/retiring/{epoch}".format(
            epoch=quote(str(epoch), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PoolRetirement | None:
    if response.status_code == 200:
        response_200 = PoolRetirement.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PoolRetirement]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    epoch: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolRetirementsByEpochNetwork | Unset = UNSET,
) -> Response[ErrorResponse | PoolRetirement]:
    """List stake pools retiring in an epoch

     Retrieves a paginated list of stake pool retirements by epoch number on the Cardano network

    Args:
        epoch (int):
        network (GetPoolRetirementsByEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PoolRetirement]
    """

    kwargs = _get_kwargs(
        epoch=epoch,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    epoch: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolRetirementsByEpochNetwork | Unset = UNSET,
) -> ErrorResponse | PoolRetirement | None:
    """List stake pools retiring in an epoch

     Retrieves a paginated list of stake pool retirements by epoch number on the Cardano network

    Args:
        epoch (int):
        network (GetPoolRetirementsByEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PoolRetirement
    """

    return sync_detailed(
        epoch=epoch,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    epoch: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolRetirementsByEpochNetwork | Unset = UNSET,
) -> Response[ErrorResponse | PoolRetirement]:
    """List stake pools retiring in an epoch

     Retrieves a paginated list of stake pool retirements by epoch number on the Cardano network

    Args:
        epoch (int):
        network (GetPoolRetirementsByEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PoolRetirement]
    """

    kwargs = _get_kwargs(
        epoch=epoch,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    epoch: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolRetirementsByEpochNetwork | Unset = UNSET,
) -> ErrorResponse | PoolRetirement | None:
    """List stake pools retiring in an epoch

     Retrieves a paginated list of stake pool retirements by epoch number on the Cardano network

    Args:
        epoch (int):
        network (GetPoolRetirementsByEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PoolRetirement
    """

    return (
        await asyncio_detailed(
            epoch=epoch,
            client=client,
            network=network,
        )
    ).parsed
