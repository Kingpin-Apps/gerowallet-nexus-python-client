from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_transaction_utx_os_network import GetTransactionUtxOsNetwork
from ...models.transaction_utx_os_dto import TransactionUTXOsDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tx_hash: str,
    *,
    network: GetTransactionUtxOsNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/transactions/{tx_hash}/utxos".format(
            tx_hash=quote(str(tx_hash), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TransactionUTXOsDto | None:
    if response.status_code == 200:
        response_200 = TransactionUTXOsDto.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | TransactionUTXOsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionUtxOsNetwork | Unset = UNSET,
) -> Response[ErrorResponse | TransactionUTXOsDto]:
    """Get the inputs and outputs of a Cardano transaction

     Return the inputs and UTXOs of the specific transaction.

    Args:
        tx_hash (str):
        network (GetTransactionUtxOsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TransactionUTXOsDto]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionUtxOsNetwork | Unset = UNSET,
) -> ErrorResponse | TransactionUTXOsDto | None:
    """Get the inputs and outputs of a Cardano transaction

     Return the inputs and UTXOs of the specific transaction.

    Args:
        tx_hash (str):
        network (GetTransactionUtxOsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TransactionUTXOsDto
    """

    return sync_detailed(
        tx_hash=tx_hash,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionUtxOsNetwork | Unset = UNSET,
) -> Response[ErrorResponse | TransactionUTXOsDto]:
    """Get the inputs and outputs of a Cardano transaction

     Return the inputs and UTXOs of the specific transaction.

    Args:
        tx_hash (str):
        network (GetTransactionUtxOsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TransactionUTXOsDto]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionUtxOsNetwork | Unset = UNSET,
) -> ErrorResponse | TransactionUTXOsDto | None:
    """Get the inputs and outputs of a Cardano transaction

     Return the inputs and UTXOs of the specific transaction.

    Args:
        tx_hash (str):
        network (GetTransactionUtxOsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TransactionUTXOsDto
    """

    return (
        await asyncio_detailed(
            tx_hash=tx_hash,
            client=client,
            network=network,
        )
    ).parsed
