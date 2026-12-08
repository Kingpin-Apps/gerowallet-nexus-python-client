from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_latest_epoch_parameters_network import GetLatestEpochParametersNetwork
from ...models.protocol_params_dto import ProtocolParamsDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetLatestEpochParametersNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/epoch/latest/parameters",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | ProtocolParamsDto | None:
    if response.status_code == 200:
        response_200 = ProtocolParamsDto.from_dict(response.json())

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
) -> Response[ErrorResponse | ProtocolParamsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetLatestEpochParametersNetwork | Unset = UNSET,
) -> Response[ErrorResponse | ProtocolParamsDto]:
    """Get the current Cardano protocol parameters

     Retrieves protocol parameters for the latest (current) epoch. Returns current network configuration
    including fees, limits, staking parameters, and governance settings. Data is cached for 5 minutes to
    balance freshness and performance.

    Args:
        network (GetLatestEpochParametersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProtocolParamsDto]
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
    network: GetLatestEpochParametersNetwork | Unset = UNSET,
) -> ErrorResponse | ProtocolParamsDto | None:
    """Get the current Cardano protocol parameters

     Retrieves protocol parameters for the latest (current) epoch. Returns current network configuration
    including fees, limits, staking parameters, and governance settings. Data is cached for 5 minutes to
    balance freshness and performance.

    Args:
        network (GetLatestEpochParametersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProtocolParamsDto
    """

    return sync_detailed(
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetLatestEpochParametersNetwork | Unset = UNSET,
) -> Response[ErrorResponse | ProtocolParamsDto]:
    """Get the current Cardano protocol parameters

     Retrieves protocol parameters for the latest (current) epoch. Returns current network configuration
    including fees, limits, staking parameters, and governance settings. Data is cached for 5 minutes to
    balance freshness and performance.

    Args:
        network (GetLatestEpochParametersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProtocolParamsDto]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetLatestEpochParametersNetwork | Unset = UNSET,
) -> ErrorResponse | ProtocolParamsDto | None:
    """Get the current Cardano protocol parameters

     Retrieves protocol parameters for the latest (current) epoch. Returns current network configuration
    including fees, limits, staking parameters, and governance settings. Data is cached for 5 minutes to
    balance freshness and performance.

    Args:
        network (GetLatestEpochParametersNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProtocolParamsDto
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
        )
    ).parsed
