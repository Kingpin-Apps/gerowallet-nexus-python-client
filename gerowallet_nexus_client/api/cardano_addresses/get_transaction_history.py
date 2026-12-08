from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_transaction_history_network import GetTransactionHistoryNetwork
from ...models.transaction_history_response_dto import TransactionHistoryResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: GetTransactionHistoryNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    order: str | Unset = "asc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["page"] = page

    params["pageSize"] = page_size

    params["order"] = order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/addresses/{address}/transactions/history".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TransactionHistoryResponseDto | None:
    if response.status_code == 200:
        response_200 = TransactionHistoryResponseDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | TransactionHistoryResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionHistoryNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    order: str | Unset = "asc",
) -> Response[ErrorResponse | TransactionHistoryResponseDto]:
    """Get full transaction history for a Cardano address

     Get paginated transaction history for a Cardano address with full transaction details, UTxOs,
    sent/received amounts, and native asset transfers. The total is not counted for an address with more
    than 200,000 outputs in its history, and the page does not wait more than about two seconds for it,
    nor answer it when the chain database is busy, behind or failing: pagination.totalItems and
    pagination.totalPages are then 0, and pagination.hasNext is true when the page came back full. Page
    by pagination.hasNext. A slow count goes on, and once it has finished later requests for the same
    address get the total.

    Args:
        address (str):
        network (GetTransactionHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TransactionHistoryResponseDto]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        page=page,
        page_size=page_size,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionHistoryNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    order: str | Unset = "asc",
) -> ErrorResponse | TransactionHistoryResponseDto | None:
    """Get full transaction history for a Cardano address

     Get paginated transaction history for a Cardano address with full transaction details, UTxOs,
    sent/received amounts, and native asset transfers. The total is not counted for an address with more
    than 200,000 outputs in its history, and the page does not wait more than about two seconds for it,
    nor answer it when the chain database is busy, behind or failing: pagination.totalItems and
    pagination.totalPages are then 0, and pagination.hasNext is true when the page came back full. Page
    by pagination.hasNext. A slow count goes on, and once it has finished later requests for the same
    address get the total.

    Args:
        address (str):
        network (GetTransactionHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TransactionHistoryResponseDto
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
        page=page,
        page_size=page_size,
        order=order,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionHistoryNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    order: str | Unset = "asc",
) -> Response[ErrorResponse | TransactionHistoryResponseDto]:
    """Get full transaction history for a Cardano address

     Get paginated transaction history for a Cardano address with full transaction details, UTxOs,
    sent/received amounts, and native asset transfers. The total is not counted for an address with more
    than 200,000 outputs in its history, and the page does not wait more than about two seconds for it,
    nor answer it when the chain database is busy, behind or failing: pagination.totalItems and
    pagination.totalPages are then 0, and pagination.hasNext is true when the page came back full. Page
    by pagination.hasNext. A slow count goes on, and once it has finished later requests for the same
    address get the total.

    Args:
        address (str):
        network (GetTransactionHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TransactionHistoryResponseDto]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        page=page,
        page_size=page_size,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionHistoryNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    order: str | Unset = "asc",
) -> ErrorResponse | TransactionHistoryResponseDto | None:
    """Get full transaction history for a Cardano address

     Get paginated transaction history for a Cardano address with full transaction details, UTxOs,
    sent/received amounts, and native asset transfers. The total is not counted for an address with more
    than 200,000 outputs in its history, and the page does not wait more than about two seconds for it,
    nor answer it when the chain database is busy, behind or failing: pagination.totalItems and
    pagination.totalPages are then 0, and pagination.hasNext is true when the page came back full. Page
    by pagination.hasNext. A slow count goes on, and once it has finished later requests for the same
    address get the total.

    Args:
        address (str):
        network (GetTransactionHistoryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TransactionHistoryResponseDto
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
            page=page,
            page_size=page_size,
            order=order,
        )
    ).parsed
