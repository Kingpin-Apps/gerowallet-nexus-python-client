from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_pool_history_network import GetPoolHistoryNetwork
from ...models.pool_history_dto import PoolHistoryDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pool_id: str,
    *,
    network: GetPoolHistoryNetwork | Unset = UNSET,
    count: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["count"] = count

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/pools/{pool_id}/history".format(
            pool_id=quote(str(pool_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PoolHistoryDto | None:
    if response.status_code == 200:
        response_200 = PoolHistoryDto.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PoolHistoryDto]:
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
    network: GetPoolHistoryNetwork | Unset = UNSET,
    count: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[ErrorResponse | PoolHistoryDto]:
    """Get the epoch-by-epoch history of a stake pool

     Retrieves the per-epoch stake and performance history for a specific Cardano stake pool, oldest
    epoch first. Omit both `count` and `page` to receive the complete history in one response. Supplying
    either one pages the result: `count` defaults to 100 and `page` defaults to 1, matching Blockfrost's
    conventions.

    Args:
        pool_id (str):
        network (GetPoolHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        count (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PoolHistoryDto]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        network=network,
        count=count,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolHistoryNetwork | Unset = UNSET,
    count: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> ErrorResponse | PoolHistoryDto | None:
    """Get the epoch-by-epoch history of a stake pool

     Retrieves the per-epoch stake and performance history for a specific Cardano stake pool, oldest
    epoch first. Omit both `count` and `page` to receive the complete history in one response. Supplying
    either one pages the result: `count` defaults to 100 and `page` defaults to 1, matching Blockfrost's
    conventions.

    Args:
        pool_id (str):
        network (GetPoolHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        count (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PoolHistoryDto
    """

    return sync_detailed(
        pool_id=pool_id,
        client=client,
        network=network,
        count=count,
        page=page,
    ).parsed


async def asyncio_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolHistoryNetwork | Unset = UNSET,
    count: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[ErrorResponse | PoolHistoryDto]:
    """Get the epoch-by-epoch history of a stake pool

     Retrieves the per-epoch stake and performance history for a specific Cardano stake pool, oldest
    epoch first. Omit both `count` and `page` to receive the complete history in one response. Supplying
    either one pages the result: `count` defaults to 100 and `page` defaults to 1, matching Blockfrost's
    conventions.

    Args:
        pool_id (str):
        network (GetPoolHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        count (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PoolHistoryDto]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        network=network,
        count=count,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPoolHistoryNetwork | Unset = UNSET,
    count: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> ErrorResponse | PoolHistoryDto | None:
    """Get the epoch-by-epoch history of a stake pool

     Retrieves the per-epoch stake and performance history for a specific Cardano stake pool, oldest
    epoch first. Omit both `count` and `page` to receive the complete history in one response. Supplying
    either one pages the result: `count` defaults to 100 and `page` defaults to 1, matching Blockfrost's
    conventions.

    Args:
        pool_id (str):
        network (GetPoolHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        count (int | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PoolHistoryDto
    """

    return (
        await asyncio_detailed(
            pool_id=pool_id,
            client=client,
            network=network,
            count=count,
            page=page,
        )
    ).parsed
