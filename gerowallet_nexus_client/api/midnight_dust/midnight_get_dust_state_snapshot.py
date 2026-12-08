from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sidecar_dust_state_snapshot_response import SidecarDustStateSnapshotResponse
from ...types import UNSET, Response


def _get_kwargs(
    network: str,
    *,
    registered_at: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["registeredAt"] = registered_at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/dust/state-snapshot".format(
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> SidecarDustStateSnapshotResponse | None:
    if response.status_code == 200:
        response_200 = SidecarDustStateSnapshotResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SidecarDustStateSnapshotResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    registered_at: str,
) -> Response[SidecarDustStateSnapshotResponse]:
    """Get DUST state snapshot

     Dust-ledger sync-bootstrap snapshot taken before the wallet's DUST registration time. The wallet
    restores it with its own key and replays only the tail.

    Args:
        network (str):
        registered_at (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SidecarDustStateSnapshotResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        registered_at=registered_at,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    registered_at: str,
) -> SidecarDustStateSnapshotResponse | None:
    """Get DUST state snapshot

     Dust-ledger sync-bootstrap snapshot taken before the wallet's DUST registration time. The wallet
    restores it with its own key and replays only the tail.

    Args:
        network (str):
        registered_at (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SidecarDustStateSnapshotResponse
    """

    return sync_detailed(
        network=network,
        client=client,
        registered_at=registered_at,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    registered_at: str,
) -> Response[SidecarDustStateSnapshotResponse]:
    """Get DUST state snapshot

     Dust-ledger sync-bootstrap snapshot taken before the wallet's DUST registration time. The wallet
    restores it with its own key and replays only the tail.

    Args:
        network (str):
        registered_at (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SidecarDustStateSnapshotResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        registered_at=registered_at,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    registered_at: str,
) -> SidecarDustStateSnapshotResponse | None:
    """Get DUST state snapshot

     Dust-ledger sync-bootstrap snapshot taken before the wallet's DUST registration time. The wallet
    restores it with its own key and replays only the tail.

    Args:
        network (str):
        registered_at (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SidecarDustStateSnapshotResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            registered_at=registered_at,
        )
    ).parsed
