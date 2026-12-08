from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.midnight_network_status_dto import MidnightNetworkStatusDto
from ...types import Response


def _get_kwargs(
    network: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/status".format(
            network=quote(str(network), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MidnightNetworkStatusDto | None:
    if response.status_code == 200:
        response_200 = MidnightNetworkStatusDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MidnightNetworkStatusDto]:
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
) -> Response[MidnightNetworkStatusDto]:
    """Get network status

     Whether this network's write routes accept transactions from this caller now (writesOpen, with the
    same reason as their 501 MIDNIGHT_NETWORK_UPGRADING and a message to show while they are closed),
    the ledger Nexus builds transactions with, the last tip read from the indexer Nexus reads (height,
    ISO-8601 time and ageSeconds computed on the server, which keeps growing while that indexer is
    stopped or unreachable), settled (that tip is at most 30 seconds old, the same rule as the DUST
    reads) and the oldest wallet build per platform that may write (null: no minimum: extension a
    version, iOS and Android build numbers). A read: it answers 200 while the write routes answer 501. A
    value Nexus has not read yet is null. The tip is re-read when older than 5 seconds (a poll after an
    idle gap waits for the fresh one, at most 3 seconds) and the ledger every 30 seconds.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MidnightNetworkStatusDto]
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
) -> MidnightNetworkStatusDto | None:
    """Get network status

     Whether this network's write routes accept transactions from this caller now (writesOpen, with the
    same reason as their 501 MIDNIGHT_NETWORK_UPGRADING and a message to show while they are closed),
    the ledger Nexus builds transactions with, the last tip read from the indexer Nexus reads (height,
    ISO-8601 time and ageSeconds computed on the server, which keeps growing while that indexer is
    stopped or unreachable), settled (that tip is at most 30 seconds old, the same rule as the DUST
    reads) and the oldest wallet build per platform that may write (null: no minimum: extension a
    version, iOS and Android build numbers). A read: it answers 200 while the write routes answer 501. A
    value Nexus has not read yet is null. The tip is re-read when older than 5 seconds (a poll after an
    idle gap waits for the fresh one, at most 3 seconds) and the ledger every 30 seconds.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MidnightNetworkStatusDto
    """

    return sync_detailed(
        network=network,
        client=client,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[MidnightNetworkStatusDto]:
    """Get network status

     Whether this network's write routes accept transactions from this caller now (writesOpen, with the
    same reason as their 501 MIDNIGHT_NETWORK_UPGRADING and a message to show while they are closed),
    the ledger Nexus builds transactions with, the last tip read from the indexer Nexus reads (height,
    ISO-8601 time and ageSeconds computed on the server, which keeps growing while that indexer is
    stopped or unreachable), settled (that tip is at most 30 seconds old, the same rule as the DUST
    reads) and the oldest wallet build per platform that may write (null: no minimum: extension a
    version, iOS and Android build numbers). A read: it answers 200 while the write routes answer 501. A
    value Nexus has not read yet is null. The tip is re-read when older than 5 seconds (a poll after an
    idle gap waits for the fresh one, at most 3 seconds) and the ledger every 30 seconds.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MidnightNetworkStatusDto]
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
) -> MidnightNetworkStatusDto | None:
    """Get network status

     Whether this network's write routes accept transactions from this caller now (writesOpen, with the
    same reason as their 501 MIDNIGHT_NETWORK_UPGRADING and a message to show while they are closed),
    the ledger Nexus builds transactions with, the last tip read from the indexer Nexus reads (height,
    ISO-8601 time and ageSeconds computed on the server, which keeps growing while that indexer is
    stopped or unreachable), settled (that tip is at most 30 seconds old, the same rule as the DUST
    reads) and the oldest wallet build per platform that may write (null: no minimum: extension a
    version, iOS and Android build numbers). A read: it answers 200 while the write routes answer 501. A
    value Nexus has not read yet is null. The tip is re-read when older than 5 seconds (a poll after an
    idle gap waits for the fresh one, at most 3 seconds) and the ledger every 30 seconds.

    Args:
        network (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MidnightNetworkStatusDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
        )
    ).parsed
