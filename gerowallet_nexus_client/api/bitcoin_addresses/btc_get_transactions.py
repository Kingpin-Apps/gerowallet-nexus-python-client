from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bitcoin_address_tx_page_dto import BitcoinAddressTxPageDto
from ...models.btc_get_transactions_network import BtcGetTransactionsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: BtcGetTransactionsNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["from"] = from_

    params["to"] = to

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/addresses/{address}/txs".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BitcoinAddressTxPageDto | None:
    if response.status_code == 200:
        response_200 = BitcoinAddressTxPageDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BitcoinAddressTxPageDto]:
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
    network: BtcGetTransactionsNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[BitcoinAddressTxPageDto]:
    """Get confirmed transaction history for address

     Confirmed transactions that funded OR spent from the address, descending by block height (summaries:
    txid, blockHeight, blockHash, blockTime). from/to are inclusive height bounds. cursor is opaque
    (pass nextCursor back verbatim); limit defaults to 50, max 200. tip mirrors the utxos endpoint:
    fetched before the data, safe as a scan watermark. Busy addresses with narrow height windows may
    return fewer than limit items with nextCursor set; keep following nextCursor until it is absent.

    Args:
        address (str):
        network (BtcGetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinAddressTxPageDto]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        from_=from_,
        to=to,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionsNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> BitcoinAddressTxPageDto | None:
    """Get confirmed transaction history for address

     Confirmed transactions that funded OR spent from the address, descending by block height (summaries:
    txid, blockHeight, blockHash, blockTime). from/to are inclusive height bounds. cursor is opaque
    (pass nextCursor back verbatim); limit defaults to 50, max 200. tip mirrors the utxos endpoint:
    fetched before the data, safe as a scan watermark. Busy addresses with narrow height windows may
    return fewer than limit items with nextCursor set; keep following nextCursor until it is absent.

    Args:
        address (str):
        network (BtcGetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinAddressTxPageDto
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
        from_=from_,
        to=to,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionsNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[BitcoinAddressTxPageDto]:
    """Get confirmed transaction history for address

     Confirmed transactions that funded OR spent from the address, descending by block height (summaries:
    txid, blockHeight, blockHash, blockTime). from/to are inclusive height bounds. cursor is opaque
    (pass nextCursor back verbatim); limit defaults to 50, max 200. tip mirrors the utxos endpoint:
    fetched before the data, safe as a scan watermark. Busy addresses with narrow height windows may
    return fewer than limit items with nextCursor set; keep following nextCursor until it is absent.

    Args:
        address (str):
        network (BtcGetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinAddressTxPageDto]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        from_=from_,
        to=to,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetTransactionsNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> BitcoinAddressTxPageDto | None:
    """Get confirmed transaction history for address

     Confirmed transactions that funded OR spent from the address, descending by block height (summaries:
    txid, blockHeight, blockHash, blockTime). from/to are inclusive height bounds. cursor is opaque
    (pass nextCursor back verbatim); limit defaults to 50, max 200. tip mirrors the utxos endpoint:
    fetched before the data, safe as a scan watermark. Busy addresses with narrow height windows may
    return fewer than limit items with nextCursor set; keep following nextCursor until it is absent.

    Args:
        address (str):
        network (BtcGetTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinAddressTxPageDto
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
            from_=from_,
            to=to,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
