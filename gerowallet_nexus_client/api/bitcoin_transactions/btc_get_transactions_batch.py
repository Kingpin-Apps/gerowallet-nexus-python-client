from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bitcoin_tx_batch_request import BitcoinTxBatchRequest
from ...models.bitcoin_tx_batch_response import BitcoinTxBatchResponse
from ...models.btc_get_transactions_batch_network import BtcGetTransactionsBatchNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BitcoinTxBatchRequest,
    network: BtcGetTransactionsBatchNetwork | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/btc/txs/batch",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BitcoinTxBatchResponse | None:
    if response.status_code == 200:
        response_200 = BitcoinTxBatchResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BitcoinTxBatchResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BitcoinTxBatchRequest,
    network: BtcGetTransactionsBatchNetwork | Unset = UNSET,
) -> Response[BitcoinTxBatchResponse]:
    """Batch: get up to 250 transactions by txid

     Same verbosity guarantees as GET /{txid} (prevout-resolved inputs for confirmed txs, unmodified
    txinwitness). Response order mirrors the request; unknown txids come back as null entries. Set
    includeHex=true in the body to add raw hex per transaction.

    Args:
        network (BtcGetTransactionsBatchNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BitcoinTxBatchRequest): Batch transaction lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinTxBatchResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BitcoinTxBatchRequest,
    network: BtcGetTransactionsBatchNetwork | Unset = UNSET,
) -> BitcoinTxBatchResponse | None:
    """Batch: get up to 250 transactions by txid

     Same verbosity guarantees as GET /{txid} (prevout-resolved inputs for confirmed txs, unmodified
    txinwitness). Response order mirrors the request; unknown txids come back as null entries. Set
    includeHex=true in the body to add raw hex per transaction.

    Args:
        network (BtcGetTransactionsBatchNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BitcoinTxBatchRequest): Batch transaction lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinTxBatchResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BitcoinTxBatchRequest,
    network: BtcGetTransactionsBatchNetwork | Unset = UNSET,
) -> Response[BitcoinTxBatchResponse]:
    """Batch: get up to 250 transactions by txid

     Same verbosity guarantees as GET /{txid} (prevout-resolved inputs for confirmed txs, unmodified
    txinwitness). Response order mirrors the request; unknown txids come back as null entries. Set
    includeHex=true in the body to add raw hex per transaction.

    Args:
        network (BtcGetTransactionsBatchNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BitcoinTxBatchRequest): Batch transaction lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinTxBatchResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BitcoinTxBatchRequest,
    network: BtcGetTransactionsBatchNetwork | Unset = UNSET,
) -> BitcoinTxBatchResponse | None:
    """Batch: get up to 250 transactions by txid

     Same verbosity guarantees as GET /{txid} (prevout-resolved inputs for confirmed txs, unmodified
    txinwitness). Response order mirrors the request; unknown txids come back as null entries. Set
    includeHex=true in the body to add raw hex per transaction.

    Args:
        network (BtcGetTransactionsBatchNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BitcoinTxBatchRequest): Batch transaction lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinTxBatchResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
