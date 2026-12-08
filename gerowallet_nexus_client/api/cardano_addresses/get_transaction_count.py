from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_transaction_count_dto import AddressTransactionCountDto
from ...models.error_response import ErrorResponse
from ...models.get_transaction_count_network import GetTransactionCountNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: GetTransactionCountNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/addresses/{address}/transactions/count".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AddressTransactionCountDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AddressTransactionCountDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ErrorResponse.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AddressTransactionCountDto | ErrorResponse]:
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
    network: GetTransactionCountNetwork | Unset = UNSET,
) -> Response[AddressTransactionCountDto | ErrorResponse]:
    """Count the transactions of a Cardano address

     Number of distinct transactions that have funded or spent an output of this address, over its whole
    history. Zero for an address the chain has never seen: on Cardano an address exists the moment
    someone spends to it, so there is no 404 here. Served from cardano-db-sync, so it is available only
    on networks with a chain database configured. Cost scales with the address's lifetime output count,
    so an address with more than 200,000 outputs in its history (exchange and DEX hot wallets, busy
    script addresses) is not counted: it answers 422 with errorCode ADDRESS_HISTORY_TOO_LARGE without
    attempting the count. Page GET /api/addresses/transactions/{address} for such an address instead.
    Under that limit a count can still exceed the chain-database read query timeout (10 seconds by
    default) and return 504. So can a larger address's while the size check itself is failing: the count
    is then attempted as before.

    Args:
        address (str):
        network (GetTransactionCountNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressTransactionCountDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionCountNetwork | Unset = UNSET,
) -> AddressTransactionCountDto | ErrorResponse | None:
    """Count the transactions of a Cardano address

     Number of distinct transactions that have funded or spent an output of this address, over its whole
    history. Zero for an address the chain has never seen: on Cardano an address exists the moment
    someone spends to it, so there is no 404 here. Served from cardano-db-sync, so it is available only
    on networks with a chain database configured. Cost scales with the address's lifetime output count,
    so an address with more than 200,000 outputs in its history (exchange and DEX hot wallets, busy
    script addresses) is not counted: it answers 422 with errorCode ADDRESS_HISTORY_TOO_LARGE without
    attempting the count. Page GET /api/addresses/transactions/{address} for such an address instead.
    Under that limit a count can still exceed the chain-database read query timeout (10 seconds by
    default) and return 504. So can a larger address's while the size check itself is failing: the count
    is then attempted as before.

    Args:
        address (str):
        network (GetTransactionCountNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressTransactionCountDto | ErrorResponse
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionCountNetwork | Unset = UNSET,
) -> Response[AddressTransactionCountDto | ErrorResponse]:
    """Count the transactions of a Cardano address

     Number of distinct transactions that have funded or spent an output of this address, over its whole
    history. Zero for an address the chain has never seen: on Cardano an address exists the moment
    someone spends to it, so there is no 404 here. Served from cardano-db-sync, so it is available only
    on networks with a chain database configured. Cost scales with the address's lifetime output count,
    so an address with more than 200,000 outputs in its history (exchange and DEX hot wallets, busy
    script addresses) is not counted: it answers 422 with errorCode ADDRESS_HISTORY_TOO_LARGE without
    attempting the count. Page GET /api/addresses/transactions/{address} for such an address instead.
    Under that limit a count can still exceed the chain-database read query timeout (10 seconds by
    default) and return 504. So can a larger address's while the size check itself is failing: the count
    is then attempted as before.

    Args:
        address (str):
        network (GetTransactionCountNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressTransactionCountDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionCountNetwork | Unset = UNSET,
) -> AddressTransactionCountDto | ErrorResponse | None:
    """Count the transactions of a Cardano address

     Number of distinct transactions that have funded or spent an output of this address, over its whole
    history. Zero for an address the chain has never seen: on Cardano an address exists the moment
    someone spends to it, so there is no 404 here. Served from cardano-db-sync, so it is available only
    on networks with a chain database configured. Cost scales with the address's lifetime output count,
    so an address with more than 200,000 outputs in its history (exchange and DEX hot wallets, busy
    script addresses) is not counted: it answers 422 with errorCode ADDRESS_HISTORY_TOO_LARGE without
    attempting the count. Page GET /api/addresses/transactions/{address} for such an address instead.
    Under that limit a count can still exceed the chain-database read query timeout (10 seconds by
    default) and return 504. So can a larger address's while the size check itself is failing: the count
    is then attempted as before.

    Args:
        address (str):
        network (GetTransactionCountNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressTransactionCountDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
        )
    ).parsed
