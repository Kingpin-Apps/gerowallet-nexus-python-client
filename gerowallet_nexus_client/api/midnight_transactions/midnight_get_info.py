from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.midnight_network_info_dto import MidnightNetworkInfoDto
from ...types import Response


def _get_kwargs(
    network: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/info".format(
            network=quote(str(network), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MidnightNetworkInfoDto | None:
    if response.status_code == 200:
        response_200 = MidnightNetworkInfoDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MidnightNetworkInfoDto]:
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
) -> Response[MidnightNetworkInfoDto]:
    """Get network info

     Network endpoints plus current era for the wallet's WalletFacade.init(). Returns the public Nexus
    indexer URLs (GraphQL over HTTP and WebSocket) the wallet must hit, the prover-server URL (null in
    Phase 1), and the current substrate spec_version and chain tip. substrateNodeUri is omitted: Nexus
    does not serve a public node RPC.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MidnightNetworkInfoDto]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
) -> MidnightNetworkInfoDto | None:
    """Get network info

     Network endpoints plus current era for the wallet's WalletFacade.init(). Returns the public Nexus
    indexer URLs (GraphQL over HTTP and WebSocket) the wallet must hit, the prover-server URL (null in
    Phase 1), and the current substrate spec_version and chain tip. substrateNodeUri is omitted: Nexus
    does not serve a public node RPC.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MidnightNetworkInfoDto
    """

    return sync_detailed(
        network=network,
        client=client,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[MidnightNetworkInfoDto]:
    """Get network info

     Network endpoints plus current era for the wallet's WalletFacade.init(). Returns the public Nexus
    indexer URLs (GraphQL over HTTP and WebSocket) the wallet must hit, the prover-server URL (null in
    Phase 1), and the current substrate spec_version and chain tip. substrateNodeUri is omitted: Nexus
    does not serve a public node RPC.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MidnightNetworkInfoDto]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
) -> MidnightNetworkInfoDto | None:
    """Get network info

     Network endpoints plus current era for the wallet's WalletFacade.init(). Returns the public Nexus
    indexer URLs (GraphQL over HTTP and WebSocket) the wallet must hit, the prover-server URL (null in
    Phase 1), and the current substrate spec_version and chain tip. substrateNodeUri is omitted: Nexus
    does not serve a public node RPC.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MidnightNetworkInfoDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
        )
    ).parsed
