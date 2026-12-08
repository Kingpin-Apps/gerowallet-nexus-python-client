from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_epoch_params_network import GetEpochParamsNetwork
from ...models.protocol_params_dto import ProtocolParamsDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetEpochParamsNetwork | Unset = UNSET,
    epoch_no: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["epoch_no"] = epoch_no

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/epoch/params",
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
    network: GetEpochParamsNetwork | Unset = UNSET,
    epoch_no: int | Unset = UNSET,
) -> Response[ErrorResponse | ProtocolParamsDto]:
    """Get protocol parameters for a Cardano epoch

     Retrieves protocol parameters for a specific epoch, or for the latest (current) epoch when epoch_no
    is omitted. Protocol parameters are immutable historical data that define network configuration.
    Includes fees, limits, staking parameters, and governance settings.

    Args:
        network (GetEpochParamsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        epoch_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProtocolParamsDto]
    """

    kwargs = _get_kwargs(
        network=network,
        epoch_no=epoch_no,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochParamsNetwork | Unset = UNSET,
    epoch_no: int | Unset = UNSET,
) -> ErrorResponse | ProtocolParamsDto | None:
    """Get protocol parameters for a Cardano epoch

     Retrieves protocol parameters for a specific epoch, or for the latest (current) epoch when epoch_no
    is omitted. Protocol parameters are immutable historical data that define network configuration.
    Includes fees, limits, staking parameters, and governance settings.

    Args:
        network (GetEpochParamsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        epoch_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProtocolParamsDto
    """

    return sync_detailed(
        client=client,
        network=network,
        epoch_no=epoch_no,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochParamsNetwork | Unset = UNSET,
    epoch_no: int | Unset = UNSET,
) -> Response[ErrorResponse | ProtocolParamsDto]:
    """Get protocol parameters for a Cardano epoch

     Retrieves protocol parameters for a specific epoch, or for the latest (current) epoch when epoch_no
    is omitted. Protocol parameters are immutable historical data that define network configuration.
    Includes fees, limits, staking parameters, and governance settings.

    Args:
        network (GetEpochParamsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        epoch_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProtocolParamsDto]
    """

    kwargs = _get_kwargs(
        network=network,
        epoch_no=epoch_no,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochParamsNetwork | Unset = UNSET,
    epoch_no: int | Unset = UNSET,
) -> ErrorResponse | ProtocolParamsDto | None:
    """Get protocol parameters for a Cardano epoch

     Retrieves protocol parameters for a specific epoch, or for the latest (current) epoch when epoch_no
    is omitted. Protocol parameters are immutable historical data that define network configuration.
    Includes fees, limits, staking parameters, and governance settings.

    Args:
        network (GetEpochParamsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        epoch_no (int | Unset):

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
            epoch_no=epoch_no,
        )
    ).parsed
