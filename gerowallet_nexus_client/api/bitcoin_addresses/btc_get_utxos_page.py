from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bitcoin_utxo_page_dto import BitcoinUtxoPageDto
from ...models.btc_get_utxos_page_network import BtcGetUtxosPageNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: BtcGetUtxosPageNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    include_ordinals: bool | Unset = UNSET,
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

    params["includeOrdinals"] = include_ordinals

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/addresses/{address}/utxos/page".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BitcoinUtxoPageDto | None:
    if response.status_code == 200:
        response_200 = BitcoinUtxoPageDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BitcoinUtxoPageDto]:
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
    network: BtcGetUtxosPageNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    include_ordinals: bool | Unset = UNSET,
) -> Response[BitcoinUtxoPageDto]:
    """Get unspent outputs for address, paged

     Unspent outputs in a {data, tip, nextCursor} envelope.

    GUARANTEE (mempool): unconfirmed outputs are always included with status.confirmed=false, including
    when from/to are present. Height bounds apply to confirmed outputs only. Filter client-side on
    status.confirmed.

    data is ordered confirmed-ascending by (blockHeight, txid, vout), then unconfirmed. tip is the
    electrs tip fetched BEFORE the data query: store tip.blockHeight as your next watermark; a block
    arriving mid-request re-scans, never skips. cursor is opaque; limit defaults to 100, max 1000.
    Entries may repeat across pages when a mempool UTXO confirms mid-scan; treat (txid, vout) as the
    identity key.

    includeOrdinals=true additionally inlines per-UTXO scriptPubkey plus, for outputs ord has indexed
    (ordinalsIndexed=true), inscriptions (inscription IDs) and runes (runeId in block:tx form, best-
    effort). ordinalsIndexed=false means ord has not examined the output yet and both fields are omitted
    rather than reported empty. Fails with 503 if ord is unavailable, 502 if its bulk response does not
    cover every requested outpoint.

    Args:
        address (str):
        network (BtcGetUtxosPageNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        include_ordinals (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinUtxoPageDto]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        from_=from_,
        to=to,
        cursor=cursor,
        limit=limit,
        include_ordinals=include_ordinals,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosPageNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    include_ordinals: bool | Unset = UNSET,
) -> BitcoinUtxoPageDto | None:
    """Get unspent outputs for address, paged

     Unspent outputs in a {data, tip, nextCursor} envelope.

    GUARANTEE (mempool): unconfirmed outputs are always included with status.confirmed=false, including
    when from/to are present. Height bounds apply to confirmed outputs only. Filter client-side on
    status.confirmed.

    data is ordered confirmed-ascending by (blockHeight, txid, vout), then unconfirmed. tip is the
    electrs tip fetched BEFORE the data query: store tip.blockHeight as your next watermark; a block
    arriving mid-request re-scans, never skips. cursor is opaque; limit defaults to 100, max 1000.
    Entries may repeat across pages when a mempool UTXO confirms mid-scan; treat (txid, vout) as the
    identity key.

    includeOrdinals=true additionally inlines per-UTXO scriptPubkey plus, for outputs ord has indexed
    (ordinalsIndexed=true), inscriptions (inscription IDs) and runes (runeId in block:tx form, best-
    effort). ordinalsIndexed=false means ord has not examined the output yet and both fields are omitted
    rather than reported empty. Fails with 503 if ord is unavailable, 502 if its bulk response does not
    cover every requested outpoint.

    Args:
        address (str):
        network (BtcGetUtxosPageNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        include_ordinals (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinUtxoPageDto
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
        from_=from_,
        to=to,
        cursor=cursor,
        limit=limit,
        include_ordinals=include_ordinals,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosPageNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    include_ordinals: bool | Unset = UNSET,
) -> Response[BitcoinUtxoPageDto]:
    """Get unspent outputs for address, paged

     Unspent outputs in a {data, tip, nextCursor} envelope.

    GUARANTEE (mempool): unconfirmed outputs are always included with status.confirmed=false, including
    when from/to are present. Height bounds apply to confirmed outputs only. Filter client-side on
    status.confirmed.

    data is ordered confirmed-ascending by (blockHeight, txid, vout), then unconfirmed. tip is the
    electrs tip fetched BEFORE the data query: store tip.blockHeight as your next watermark; a block
    arriving mid-request re-scans, never skips. cursor is opaque; limit defaults to 100, max 1000.
    Entries may repeat across pages when a mempool UTXO confirms mid-scan; treat (txid, vout) as the
    identity key.

    includeOrdinals=true additionally inlines per-UTXO scriptPubkey plus, for outputs ord has indexed
    (ordinalsIndexed=true), inscriptions (inscription IDs) and runes (runeId in block:tx form, best-
    effort). ordinalsIndexed=false means ord has not examined the output yet and both fields are omitted
    rather than reported empty. Fails with 503 if ord is unavailable, 502 if its bulk response does not
    cover every requested outpoint.

    Args:
        address (str):
        network (BtcGetUtxosPageNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        include_ordinals (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinUtxoPageDto]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
        from_=from_,
        to=to,
        cursor=cursor,
        limit=limit,
        include_ordinals=include_ordinals,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetUtxosPageNetwork | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    include_ordinals: bool | Unset = UNSET,
) -> BitcoinUtxoPageDto | None:
    """Get unspent outputs for address, paged

     Unspent outputs in a {data, tip, nextCursor} envelope.

    GUARANTEE (mempool): unconfirmed outputs are always included with status.confirmed=false, including
    when from/to are present. Height bounds apply to confirmed outputs only. Filter client-side on
    status.confirmed.

    data is ordered confirmed-ascending by (blockHeight, txid, vout), then unconfirmed. tip is the
    electrs tip fetched BEFORE the data query: store tip.blockHeight as your next watermark; a block
    arriving mid-request re-scans, never skips. cursor is opaque; limit defaults to 100, max 1000.
    Entries may repeat across pages when a mempool UTXO confirms mid-scan; treat (txid, vout) as the
    identity key.

    includeOrdinals=true additionally inlines per-UTXO scriptPubkey plus, for outputs ord has indexed
    (ordinalsIndexed=true), inscriptions (inscription IDs) and runes (runeId in block:tx form, best-
    effort). ordinalsIndexed=false means ord has not examined the output yet and both fields are omitted
    rather than reported empty. Fails with 503 if ord is unavailable, 502 if its bulk response does not
    cover every requested outpoint.

    Args:
        address (str):
        network (BtcGetUtxosPageNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_ (int | Unset):
        to (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):
        include_ordinals (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinUtxoPageDto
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
            include_ordinals=include_ordinals,
        )
    ).parsed
