from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bulk_credentials_request import BulkCredentialsRequest
from ...models.credential_utxos_dto import CredentialUtxosDto
from ...models.error_response import ErrorResponse
from ...models.get_utxos_by_payment_credentials_network import GetUtxosByPaymentCredentialsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BulkCredentialsRequest,
    network: GetUtxosByPaymentCredentialsNetwork | Unset = UNSET,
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
        "url": "/api/addresses/cred/utxos",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[CredentialUtxosDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CredentialUtxosDto.from_dict(response_200_item_data)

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
) -> Response[ErrorResponse | list[CredentialUtxosDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkCredentialsRequest,
    network: GetUtxosByPaymentCredentialsNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[CredentialUtxosDto]]:
    """Get UTxOs for many payment credentials in one call

     Unspent UTxOs for up to 25 payment credentials in a single call, answered from one query instead of
    one request per credential. Every requested credential appears in the response, in request order,
    with an empty utxos array when it holds nothing, so the response can be zipped against the request.
    The cap is 25 rather than the address batch's 50 because a credential is not one address but every
    address under it. The response is also row-capped (5000 UTxOs across the whole batch by default). If
    the cap is hit, EVERY entry carries "truncated": true and the response is incomplete - including
    entries that came back empty, because the rows are ordered newest-first across the batch rather than
    per credential. Split the request into smaller batches when you see it; the field is absent
    otherwise. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI direct SQL elsewhere. Identical response shape and identical row cap either
    way.

    Args:
        network (GetUtxosByPaymentCredentialsNetwork | Unset): Accepts either the value listed
            here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[CredentialUtxosDto]]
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
    body: BulkCredentialsRequest,
    network: GetUtxosByPaymentCredentialsNetwork | Unset = UNSET,
) -> ErrorResponse | list[CredentialUtxosDto] | None:
    """Get UTxOs for many payment credentials in one call

     Unspent UTxOs for up to 25 payment credentials in a single call, answered from one query instead of
    one request per credential. Every requested credential appears in the response, in request order,
    with an empty utxos array when it holds nothing, so the response can be zipped against the request.
    The cap is 25 rather than the address batch's 50 because a credential is not one address but every
    address under it. The response is also row-capped (5000 UTxOs across the whole batch by default). If
    the cap is hit, EVERY entry carries "truncated": true and the response is incomplete - including
    entries that came back empty, because the rows are ordered newest-first across the batch rather than
    per credential. Split the request into smaller batches when you see it; the field is absent
    otherwise. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI direct SQL elsewhere. Identical response shape and identical row cap either
    way.

    Args:
        network (GetUtxosByPaymentCredentialsNetwork | Unset): Accepts either the value listed
            here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[CredentialUtxosDto]
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkCredentialsRequest,
    network: GetUtxosByPaymentCredentialsNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[CredentialUtxosDto]]:
    """Get UTxOs for many payment credentials in one call

     Unspent UTxOs for up to 25 payment credentials in a single call, answered from one query instead of
    one request per credential. Every requested credential appears in the response, in request order,
    with an empty utxos array when it holds nothing, so the response can be zipped against the request.
    The cap is 25 rather than the address batch's 50 because a credential is not one address but every
    address under it. The response is also row-capped (5000 UTxOs across the whole batch by default). If
    the cap is hit, EVERY entry carries "truncated": true and the response is incomplete - including
    entries that came back empty, because the rows are ordered newest-first across the batch rather than
    per credential. Split the request into smaller batches when you see it; the field is absent
    otherwise. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI direct SQL elsewhere. Identical response shape and identical row cap either
    way.

    Args:
        network (GetUtxosByPaymentCredentialsNetwork | Unset): Accepts either the value listed
            here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[CredentialUtxosDto]]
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
    body: BulkCredentialsRequest,
    network: GetUtxosByPaymentCredentialsNetwork | Unset = UNSET,
) -> ErrorResponse | list[CredentialUtxosDto] | None:
    """Get UTxOs for many payment credentials in one call

     Unspent UTxOs for up to 25 payment credentials in a single call, answered from one query instead of
    one request per credential. Every requested credential appears in the response, in request order,
    with an empty utxos array when it holds nothing, so the response can be zipped against the request.
    The cap is 25 rather than the address batch's 50 because a credential is not one address but every
    address under it. The response is also row-capped (5000 UTxOs across the whole batch by default). If
    the cap is hit, EVERY entry carries "truncated": true and the response is incomplete - including
    entries that came back empty, because the rows are ordered newest-first across the batch rather than
    per credential. Split the request into smaller batches when you see it; the field is absent
    otherwise. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI direct SQL elsewhere. Identical response shape and identical row cap either
    way.

    Args:
        network (GetUtxosByPaymentCredentialsNetwork | Unset): Accepts either the value listed
            here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[CredentialUtxosDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
