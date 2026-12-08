from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_pool_delegators_network import GetPoolDelegatorsNetwork
from ...models.pool_delegator_page_dto import PoolDelegatorPageDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pool_id: str,
    *,
    network: GetPoolDelegatorsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/pools/{pool_id}/delegators".format(
            pool_id=quote(str(pool_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PoolDelegatorPageDto | None:
    if response.status_code == 200:
        response_200 = PoolDelegatorPageDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PoolDelegatorPageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolDelegatorsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 100,
) -> Response[ErrorResponse | PoolDelegatorPageDto]:
    """List the accounts delegating to a stake pool

     Every stake account currently delegating to the pool, ordered by stake address, with its current
    delegated stake (UTxO + unwithdrawn rewards). On mainnet the figures come from the chain-data
    sidecar, refreshed about every 2 hours; on preview and preprod they are read from yaci-store at
    request time. When neither can answer, the newest available yaci-store stake snapshot is served
    instead, which trails the chain tip by one epoch. The response envelope's `live` field says which
    one answered, and `epoch` means the current epoch for live figures or the snapshot epoch for the
    fallback. Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The
    cursor is opaque and endpoint-specific; do not construct or parse one. A cursor walk can cross from
    live to snapshot figures if the live source becomes unavailable part-way through; the `live` flag on
    each page says which figures that page carries.

    Args:
        pool_id (str):
        network (GetPoolDelegatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PoolDelegatorPageDto]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolDelegatorsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 100,
) -> ErrorResponse | PoolDelegatorPageDto | None:
    """List the accounts delegating to a stake pool

     Every stake account currently delegating to the pool, ordered by stake address, with its current
    delegated stake (UTxO + unwithdrawn rewards). On mainnet the figures come from the chain-data
    sidecar, refreshed about every 2 hours; on preview and preprod they are read from yaci-store at
    request time. When neither can answer, the newest available yaci-store stake snapshot is served
    instead, which trails the chain tip by one epoch. The response envelope's `live` field says which
    one answered, and `epoch` means the current epoch for live figures or the snapshot epoch for the
    fallback. Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The
    cursor is opaque and endpoint-specific; do not construct or parse one. A cursor walk can cross from
    live to snapshot figures if the live source becomes unavailable part-way through; the `live` flag on
    each page says which figures that page carries.

    Args:
        pool_id (str):
        network (GetPoolDelegatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PoolDelegatorPageDto
    """

    return sync_detailed(
        pool_id=pool_id,
        client=client,
        network=network,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolDelegatorsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 100,
) -> Response[ErrorResponse | PoolDelegatorPageDto]:
    """List the accounts delegating to a stake pool

     Every stake account currently delegating to the pool, ordered by stake address, with its current
    delegated stake (UTxO + unwithdrawn rewards). On mainnet the figures come from the chain-data
    sidecar, refreshed about every 2 hours; on preview and preprod they are read from yaci-store at
    request time. When neither can answer, the newest available yaci-store stake snapshot is served
    instead, which trails the chain tip by one epoch. The response envelope's `live` field says which
    one answered, and `epoch` means the current epoch for live figures or the snapshot epoch for the
    fallback. Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The
    cursor is opaque and endpoint-specific; do not construct or parse one. A cursor walk can cross from
    live to snapshot figures if the live source becomes unavailable part-way through; the `live` flag on
    each page says which figures that page carries.

    Args:
        pool_id (str):
        network (GetPoolDelegatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PoolDelegatorPageDto]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolDelegatorsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 100,
) -> ErrorResponse | PoolDelegatorPageDto | None:
    """List the accounts delegating to a stake pool

     Every stake account currently delegating to the pool, ordered by stake address, with its current
    delegated stake (UTxO + unwithdrawn rewards). On mainnet the figures come from the chain-data
    sidecar, refreshed about every 2 hours; on preview and preprod they are read from yaci-store at
    request time. When neither can answer, the newest available yaci-store stake snapshot is served
    instead, which trails the chain tip by one epoch. The response envelope's `live` field says which
    one answered, and `epoch` means the current epoch for live figures or the snapshot epoch for the
    fallback. Keyset-paged: pass the response's nextCursor back as the cursor parameter to continue. The
    cursor is opaque and endpoint-specific; do not construct or parse one. A cursor walk can cross from
    live to snapshot figures if the live source becomes unavailable part-way through; the `live` flag on
    each page says which figures that page carries.

    Args:
        pool_id (str):
        network (GetPoolDelegatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PoolDelegatorPageDto
    """

    return (
        await asyncio_detailed(
            pool_id=pool_id,
            client=client,
            network=network,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
