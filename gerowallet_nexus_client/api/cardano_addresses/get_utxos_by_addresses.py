from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_utxos_dto import AddressUtxosDto
from ...models.bulk_address_utxos_request import BulkAddressUtxosRequest
from ...models.error_response import ErrorResponse
from ...models.get_utxos_by_addresses_network import GetUtxosByAddressesNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BulkAddressUtxosRequest,
    network: GetUtxosByAddressesNetwork | Unset = UNSET,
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
        "url": "/api/addresses/utxos",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[AddressUtxosDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AddressUtxosDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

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
) -> Response[ErrorResponse | list[AddressUtxosDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkAddressUtxosRequest,
    network: GetUtxosByAddressesNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[AddressUtxosDto]]:
    """Get UTxOs for many Cardano addresses in one call

     Unspent UTxOs for up to 50 addresses in a single call, answered from one query instead of one
    request per address. Every requested address appears in the response, in request order, with an
    empty utxos array when it holds nothing, so the response can be zipped against the request. The
    50-address cap bounds the batch, and the response is also row-capped (5000 UTxOs across the whole
    batch by default). If the cap is hit, EVERY entry carries "truncated": true and the response is
    incomplete - including entries that came back empty, because the rows are ordered newest-first
    across the batch rather than per address. Split the request into smaller batches when you see it;
    the field is absent otherwise. Under load a batch holding 1000 UTxOs or more can be cut at its
    newest 1000, flagged the same way, so rely on the flag and not on a row count. If a single address
    is still flagged, retry, or page it with GET /api/addresses/{address}/utxos. Served by cardano-db-
    sync direct SQL, the source GET /api/addresses/{address}/utxos reads: it indexes unspent outputs, so
    the cost follows what the addresses hold and not how many outputs they ever received. The call
    answers from it or fails fast, and has no slower fallback: batches queue for up to two seconds, and
    one that finds no capacity is answered 503 CHAIN_DATABASE_BUSY; when the chain database is behind
    the chain or failing the answer is 503 CHAIN_DATABASE_UNAVAILABLE. Both carry Retry-After and the
    same request can be repeated as it is.

    Args:
        network (GetUtxosByAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAddressUtxosRequest): Bulk address UTxO lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressUtxosDto]]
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
    body: BulkAddressUtxosRequest,
    network: GetUtxosByAddressesNetwork | Unset = UNSET,
) -> ErrorResponse | list[AddressUtxosDto] | None:
    """Get UTxOs for many Cardano addresses in one call

     Unspent UTxOs for up to 50 addresses in a single call, answered from one query instead of one
    request per address. Every requested address appears in the response, in request order, with an
    empty utxos array when it holds nothing, so the response can be zipped against the request. The
    50-address cap bounds the batch, and the response is also row-capped (5000 UTxOs across the whole
    batch by default). If the cap is hit, EVERY entry carries "truncated": true and the response is
    incomplete - including entries that came back empty, because the rows are ordered newest-first
    across the batch rather than per address. Split the request into smaller batches when you see it;
    the field is absent otherwise. Under load a batch holding 1000 UTxOs or more can be cut at its
    newest 1000, flagged the same way, so rely on the flag and not on a row count. If a single address
    is still flagged, retry, or page it with GET /api/addresses/{address}/utxos. Served by cardano-db-
    sync direct SQL, the source GET /api/addresses/{address}/utxos reads: it indexes unspent outputs, so
    the cost follows what the addresses hold and not how many outputs they ever received. The call
    answers from it or fails fast, and has no slower fallback: batches queue for up to two seconds, and
    one that finds no capacity is answered 503 CHAIN_DATABASE_BUSY; when the chain database is behind
    the chain or failing the answer is 503 CHAIN_DATABASE_UNAVAILABLE. Both carry Retry-After and the
    same request can be repeated as it is.

    Args:
        network (GetUtxosByAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAddressUtxosRequest): Bulk address UTxO lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressUtxosDto]
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkAddressUtxosRequest,
    network: GetUtxosByAddressesNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[AddressUtxosDto]]:
    """Get UTxOs for many Cardano addresses in one call

     Unspent UTxOs for up to 50 addresses in a single call, answered from one query instead of one
    request per address. Every requested address appears in the response, in request order, with an
    empty utxos array when it holds nothing, so the response can be zipped against the request. The
    50-address cap bounds the batch, and the response is also row-capped (5000 UTxOs across the whole
    batch by default). If the cap is hit, EVERY entry carries "truncated": true and the response is
    incomplete - including entries that came back empty, because the rows are ordered newest-first
    across the batch rather than per address. Split the request into smaller batches when you see it;
    the field is absent otherwise. Under load a batch holding 1000 UTxOs or more can be cut at its
    newest 1000, flagged the same way, so rely on the flag and not on a row count. If a single address
    is still flagged, retry, or page it with GET /api/addresses/{address}/utxos. Served by cardano-db-
    sync direct SQL, the source GET /api/addresses/{address}/utxos reads: it indexes unspent outputs, so
    the cost follows what the addresses hold and not how many outputs they ever received. The call
    answers from it or fails fast, and has no slower fallback: batches queue for up to two seconds, and
    one that finds no capacity is answered 503 CHAIN_DATABASE_BUSY; when the chain database is behind
    the chain or failing the answer is 503 CHAIN_DATABASE_UNAVAILABLE. Both carry Retry-After and the
    same request can be repeated as it is.

    Args:
        network (GetUtxosByAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAddressUtxosRequest): Bulk address UTxO lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressUtxosDto]]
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
    body: BulkAddressUtxosRequest,
    network: GetUtxosByAddressesNetwork | Unset = UNSET,
) -> ErrorResponse | list[AddressUtxosDto] | None:
    """Get UTxOs for many Cardano addresses in one call

     Unspent UTxOs for up to 50 addresses in a single call, answered from one query instead of one
    request per address. Every requested address appears in the response, in request order, with an
    empty utxos array when it holds nothing, so the response can be zipped against the request. The
    50-address cap bounds the batch, and the response is also row-capped (5000 UTxOs across the whole
    batch by default). If the cap is hit, EVERY entry carries "truncated": true and the response is
    incomplete - including entries that came back empty, because the rows are ordered newest-first
    across the batch rather than per address. Split the request into smaller batches when you see it;
    the field is absent otherwise. Under load a batch holding 1000 UTxOs or more can be cut at its
    newest 1000, flagged the same way, so rely on the flag and not on a row count. If a single address
    is still flagged, retry, or page it with GET /api/addresses/{address}/utxos. Served by cardano-db-
    sync direct SQL, the source GET /api/addresses/{address}/utxos reads: it indexes unspent outputs, so
    the cost follows what the addresses hold and not how many outputs they ever received. The call
    answers from it or fails fast, and has no slower fallback: batches queue for up to two seconds, and
    one that finds no capacity is answered 503 CHAIN_DATABASE_BUSY; when the chain database is behind
    the chain or failing the answer is 503 CHAIN_DATABASE_UNAVAILABLE. Both carry Retry-After and the
    same request can be repeated as it is.

    Args:
        network (GetUtxosByAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAddressUtxosRequest): Bulk address UTxO lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressUtxosDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
