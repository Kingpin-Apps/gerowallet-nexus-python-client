from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.epoch_dto import EpochDto
from ...models.error_response import ErrorResponse
from ...models.get_epoch_network import GetEpochNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    epoch_no: int,
    *,
    network: GetEpochNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/epoch/{epoch_no}".format(
            epoch_no=quote(str(epoch_no), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EpochDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = EpochDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EpochDto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    epoch_no: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochNetwork | Unset = UNSET,
) -> Response[EpochDto | ErrorResponse]:
    """Get a Cardano epoch by number

     Retrieves aggregate statistics for a specific epoch: block and transaction counts, total output,
    total fees, the epoch's time boundaries, and the total active stake snapshotted for it. Closed
    epochs are immutable; the current epoch's counts grow until it ends. Served from cardano-db-sync, so
    it is available only on networks with a db-sync datasource configured.

    Args:
        epoch_no (int):
        network (GetEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EpochDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        epoch_no=epoch_no,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    epoch_no: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochNetwork | Unset = UNSET,
) -> EpochDto | ErrorResponse | None:
    """Get a Cardano epoch by number

     Retrieves aggregate statistics for a specific epoch: block and transaction counts, total output,
    total fees, the epoch's time boundaries, and the total active stake snapshotted for it. Closed
    epochs are immutable; the current epoch's counts grow until it ends. Served from cardano-db-sync, so
    it is available only on networks with a db-sync datasource configured.

    Args:
        epoch_no (int):
        network (GetEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EpochDto | ErrorResponse
    """

    return sync_detailed(
        epoch_no=epoch_no,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    epoch_no: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochNetwork | Unset = UNSET,
) -> Response[EpochDto | ErrorResponse]:
    """Get a Cardano epoch by number

     Retrieves aggregate statistics for a specific epoch: block and transaction counts, total output,
    total fees, the epoch's time boundaries, and the total active stake snapshotted for it. Closed
    epochs are immutable; the current epoch's counts grow until it ends. Served from cardano-db-sync, so
    it is available only on networks with a db-sync datasource configured.

    Args:
        epoch_no (int):
        network (GetEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EpochDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        epoch_no=epoch_no,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    epoch_no: int,
    *,
    client: AuthenticatedClient | Client,
    network: GetEpochNetwork | Unset = UNSET,
) -> EpochDto | ErrorResponse | None:
    """Get a Cardano epoch by number

     Retrieves aggregate statistics for a specific epoch: block and transaction counts, total output,
    total fees, the epoch's time boundaries, and the total active stake snapshotted for it. Closed
    epochs are immutable; the current epoch's counts grow until it ends. Served from cardano-db-sync, so
    it is available only on networks with a db-sync datasource configured.

    Args:
        epoch_no (int):
        network (GetEpochNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EpochDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            epoch_no=epoch_no,
            client=client,
            network=network,
        )
    ).parsed
