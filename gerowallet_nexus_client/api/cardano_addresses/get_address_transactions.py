from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_transaction_dto import AddressTransactionDto
from ...models.error_response import ErrorResponse
from ...models.get_address_transactions_network import GetAddressTransactionsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: GetAddressTransactionsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    from_block_height: int | Unset = UNSET,
    to_block_height: int | Unset = UNSET,
    order: str | Unset = "asc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["page"] = page

    params["pageSize"] = page_size

    params["fromBlockHeight"] = from_block_height

    params["toBlockHeight"] = to_block_height

    params["order"] = order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/addresses/transactions/{address}".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[AddressTransactionDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AddressTransactionDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[AddressTransactionDto]]:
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
    network: GetAddressTransactionsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    from_block_height: int | Unset = UNSET,
    to_block_height: int | Unset = UNSET,
    order: str | Unset = "asc",
) -> Response[ErrorResponse | list[AddressTransactionDto]]:
    """List transaction hashes for a Cardano address

     Get transaction history for a Cardano address with pagination support. Returns a paginated list of
    transactions with detailed input/output information and smart contract interactions.

    Args:
        address (str):
        network (GetAddressTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        from_block_height (int | Unset):
        to_block_height (int | Unset):
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressTransactionDto]]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        page=page,
        page_size=page_size,
        from_block_height=from_block_height,
        to_block_height=to_block_height,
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
    network: GetAddressTransactionsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    from_block_height: int | Unset = UNSET,
    to_block_height: int | Unset = UNSET,
    order: str | Unset = "asc",
) -> ErrorResponse | list[AddressTransactionDto] | None:
    """List transaction hashes for a Cardano address

     Get transaction history for a Cardano address with pagination support. Returns a paginated list of
    transactions with detailed input/output information and smart contract interactions.

    Args:
        address (str):
        network (GetAddressTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        from_block_height (int | Unset):
        to_block_height (int | Unset):
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressTransactionDto]
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
        page=page,
        page_size=page_size,
        from_block_height=from_block_height,
        to_block_height=to_block_height,
        order=order,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAddressTransactionsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    from_block_height: int | Unset = UNSET,
    to_block_height: int | Unset = UNSET,
    order: str | Unset = "asc",
) -> Response[ErrorResponse | list[AddressTransactionDto]]:
    """List transaction hashes for a Cardano address

     Get transaction history for a Cardano address with pagination support. Returns a paginated list of
    transactions with detailed input/output information and smart contract interactions.

    Args:
        address (str):
        network (GetAddressTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        from_block_height (int | Unset):
        to_block_height (int | Unset):
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressTransactionDto]]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        page=page,
        page_size=page_size,
        from_block_height=from_block_height,
        to_block_height=to_block_height,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAddressTransactionsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
    from_block_height: int | Unset = UNSET,
    to_block_height: int | Unset = UNSET,
    order: str | Unset = "asc",
) -> ErrorResponse | list[AddressTransactionDto] | None:
    """List transaction hashes for a Cardano address

     Get transaction history for a Cardano address with pagination support. Returns a paginated list of
    transactions with detailed input/output information and smart contract interactions.

    Args:
        address (str):
        network (GetAddressTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.
        from_block_height (int | Unset):
        to_block_height (int | Unset):
        order (str | Unset):  Default: 'asc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressTransactionDto]
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
            page=page,
            page_size=page_size,
            from_block_height=from_block_height,
            to_block_height=to_block_height,
            order=order,
        )
    ).parsed
