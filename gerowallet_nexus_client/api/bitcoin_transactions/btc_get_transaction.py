from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bitcoin_transaction_dto import BitcoinTransactionDto
from ...models.btc_get_transaction_network import BtcGetTransactionNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    txid: str,
    *,
    network: BtcGetTransactionNetwork | Unset = UNSET,
    include_hex: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["includeHex"] = include_hex

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/txs/{txid}".format(
            txid=quote(str(txid), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BitcoinTransactionDto | None:
    if response.status_code == 200:
        response_200 = BitcoinTransactionDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BitcoinTransactionDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionNetwork | Unset = UNSET,
    include_hex: bool | Unset = False,
) -> Response[BitcoinTransactionDto]:
    """Get transaction by txid

     getrawtransaction verbosity 2: vin[] carries prevout (scriptPubKey.address / .type) for confirmed
    transactions; mempool transactions return inputs without prevout (no undo data). txinwitness is
    passed through unmodified. Monetary values are BTC-denominated. includeHex=true adds the raw hex in
    the same payload. Requires bitcoind txindex=1 for non-mempool txs.

    Args:
        txid (str):
        network (BtcGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        include_hex (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinTransactionDto]
    """

    kwargs = _get_kwargs(
        txid=txid,
        network=network,
        include_hex=include_hex,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionNetwork | Unset = UNSET,
    include_hex: bool | Unset = False,
) -> BitcoinTransactionDto | None:
    """Get transaction by txid

     getrawtransaction verbosity 2: vin[] carries prevout (scriptPubKey.address / .type) for confirmed
    transactions; mempool transactions return inputs without prevout (no undo data). txinwitness is
    passed through unmodified. Monetary values are BTC-denominated. includeHex=true adds the raw hex in
    the same payload. Requires bitcoind txindex=1 for non-mempool txs.

    Args:
        txid (str):
        network (BtcGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        include_hex (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinTransactionDto
    """

    return sync_detailed(
        txid=txid,
        client=client,
        network=network,
        include_hex=include_hex,
    ).parsed


async def asyncio_detailed(
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionNetwork | Unset = UNSET,
    include_hex: bool | Unset = False,
) -> Response[BitcoinTransactionDto]:
    """Get transaction by txid

     getrawtransaction verbosity 2: vin[] carries prevout (scriptPubKey.address / .type) for confirmed
    transactions; mempool transactions return inputs without prevout (no undo data). txinwitness is
    passed through unmodified. Monetary values are BTC-denominated. includeHex=true adds the raw hex in
    the same payload. Requires bitcoind txindex=1 for non-mempool txs.

    Args:
        txid (str):
        network (BtcGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        include_hex (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinTransactionDto]
    """

    kwargs = _get_kwargs(
        txid=txid,
        network=network,
        include_hex=include_hex,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionNetwork | Unset = UNSET,
    include_hex: bool | Unset = False,
) -> BitcoinTransactionDto | None:
    """Get transaction by txid

     getrawtransaction verbosity 2: vin[] carries prevout (scriptPubKey.address / .type) for confirmed
    transactions; mempool transactions return inputs without prevout (no undo data). txinwitness is
    passed through unmodified. Monetary values are BTC-denominated. includeHex=true adds the raw hex in
    the same payload. Requires bitcoind txindex=1 for non-mempool txs.

    Args:
        txid (str):
        network (BtcGetTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        include_hex (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinTransactionDto
    """

    return (
        await asyncio_detailed(
            txid=txid,
            client=client,
            network=network,
            include_hex=include_hex,
        )
    ).parsed
