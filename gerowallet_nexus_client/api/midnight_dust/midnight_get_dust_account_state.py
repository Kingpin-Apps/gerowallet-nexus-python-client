from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sidecar_dust_account_state_response import SidecarDustAccountStateResponse
from ...types import Response


def _get_kwargs(
    network: str,
    address: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/dust/account-state/{address}".format(
            network=quote(str(network), safe=""),
            address=quote(str(address), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> SidecarDustAccountStateResponse | None:
    if response.status_code == 200:
        response_200 = SidecarDustAccountStateResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SidecarDustAccountStateResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SidecarDustAccountStateResponse]:
    """Get DUST account state

     Current DUST account state for a Midnight unshielded address: balance, per-second generation rate,
    and cap. Cheap; safe to poll. based_on_block_height and based_on_block_time (ISO-8601 UTC) are the
    tip of the Midnight indexer whose events fill the NIGHT UTxO ledger these figures are computed from,
    null until one has been read; settled is true when that block is at most 30 seconds old, meaning
    that indexer is current. While settled is false, show the figures as an estimate. settled does not
    cover the relay that copies the indexer's events into that ledger, so it is not proof that a zero or
    Unregistered answer is final.

    Args:
        network (str):
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SidecarDustAccountStateResponse]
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
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
) -> SidecarDustAccountStateResponse | None:
    """Get DUST account state

     Current DUST account state for a Midnight unshielded address: balance, per-second generation rate,
    and cap. Cheap; safe to poll. based_on_block_height and based_on_block_time (ISO-8601 UTC) are the
    tip of the Midnight indexer whose events fill the NIGHT UTxO ledger these figures are computed from,
    null until one has been read; settled is true when that block is at most 30 seconds old, meaning
    that indexer is current. While settled is false, show the figures as an estimate. settled does not
    cover the relay that copies the indexer's events into that ledger, so it is not proof that a zero or
    Unregistered answer is final.

    Args:
        network (str):
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SidecarDustAccountStateResponse
    """

    return sync_detailed(
        network=network,
        address=address,
        client=client,
    ).parsed


async def asyncio_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SidecarDustAccountStateResponse]:
    """Get DUST account state

     Current DUST account state for a Midnight unshielded address: balance, per-second generation rate,
    and cap. Cheap; safe to poll. based_on_block_height and based_on_block_time (ISO-8601 UTC) are the
    tip of the Midnight indexer whose events fill the NIGHT UTxO ledger these figures are computed from,
    null until one has been read; settled is true when that block is at most 30 seconds old, meaning
    that indexer is current. While settled is false, show the figures as an estimate. settled does not
    cover the relay that copies the indexer's events into that ledger, so it is not proof that a zero or
    Unregistered answer is final.

    Args:
        network (str):
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SidecarDustAccountStateResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
) -> SidecarDustAccountStateResponse | None:
    """Get DUST account state

     Current DUST account state for a Midnight unshielded address: balance, per-second generation rate,
    and cap. Cheap; safe to poll. based_on_block_height and based_on_block_time (ISO-8601 UTC) are the
    tip of the Midnight indexer whose events fill the NIGHT UTxO ledger these figures are computed from,
    null until one has been read; settled is true when that block is at most 30 seconds old, meaning
    that indexer is current. While settled is false, show the figures as an estimate. settled does not
    cover the relay that copies the indexer's events into that ledger, so it is not proof that a zero or
    Unregistered answer is final.

    Args:
        network (str):
        address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SidecarDustAccountStateResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            address=address,
            client=client,
        )
    ).parsed
