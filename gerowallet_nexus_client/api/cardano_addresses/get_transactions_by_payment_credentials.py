from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bulk_credentials_request import BulkCredentialsRequest
from ...models.credential_transactions_dto import CredentialTransactionsDto
from ...models.error_response import ErrorResponse
from ...models.get_transactions_by_payment_credentials_network import GetTransactionsByPaymentCredentialsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BulkCredentialsRequest,
    network: GetTransactionsByPaymentCredentialsNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["fromSlot"] = from_slot

    params["toSlot"] = to_slot

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/addresses/cred/transactions",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[CredentialTransactionsDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CredentialTransactionsDto.from_dict(response_200_item_data)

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
) -> Response[ErrorResponse | list[CredentialTransactionsDto]]:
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
    network: GetTransactionsByPaymentCredentialsNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[ErrorResponse | list[CredentialTransactionsDto]]:
    """List transactions for many payment credentials in one call

     Distinct transactions touching any address under each of up to 25 payment credentials, newest first,
    within an optional slot window. The limit applies PER CREDENTIAL, not to the response as a whole, so
    one busy credential cannot crowd the others out of the batch. Every requested credential appears in
    the response, in request order, with an empty transactions array when it has no history in the
    window. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI elsewhere. On the db-sync path the whole batch is ONE query, so it is bounded
    by one query timeout rather than one per credential; a batch containing a credential busy enough to
    exceed that timeout returns 504 for the whole batch, so split such a credential into its own
    request.

    Args:
        network (GetTransactionsByPaymentCredentialsNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        limit (int | Unset):  Default: 50.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[CredentialTransactionsDto]]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
        from_slot=from_slot,
        to_slot=to_slot,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BulkCredentialsRequest,
    network: GetTransactionsByPaymentCredentialsNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> ErrorResponse | list[CredentialTransactionsDto] | None:
    """List transactions for many payment credentials in one call

     Distinct transactions touching any address under each of up to 25 payment credentials, newest first,
    within an optional slot window. The limit applies PER CREDENTIAL, not to the response as a whole, so
    one busy credential cannot crowd the others out of the batch. Every requested credential appears in
    the response, in request order, with an empty transactions array when it has no history in the
    window. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI elsewhere. On the db-sync path the whole batch is ONE query, so it is bounded
    by one query timeout rather than one per credential; a batch containing a credential busy enough to
    exceed that timeout returns 504 for the whole batch, so split such a credential into its own
    request.

    Args:
        network (GetTransactionsByPaymentCredentialsNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        limit (int | Unset):  Default: 50.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[CredentialTransactionsDto]
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
        from_slot=from_slot,
        to_slot=to_slot,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkCredentialsRequest,
    network: GetTransactionsByPaymentCredentialsNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[ErrorResponse | list[CredentialTransactionsDto]]:
    """List transactions for many payment credentials in one call

     Distinct transactions touching any address under each of up to 25 payment credentials, newest first,
    within an optional slot window. The limit applies PER CREDENTIAL, not to the response as a whole, so
    one busy credential cannot crowd the others out of the batch. Every requested credential appears in
    the response, in request order, with an empty transactions array when it has no history in the
    window. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI elsewhere. On the db-sync path the whole batch is ONE query, so it is bounded
    by one query timeout rather than one per credential; a batch containing a credential busy enough to
    exceed that timeout returns 504 for the whole batch, so split such a credential into its own
    request.

    Args:
        network (GetTransactionsByPaymentCredentialsNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        limit (int | Unset):  Default: 50.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[CredentialTransactionsDto]]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
        from_slot=from_slot,
        to_slot=to_slot,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BulkCredentialsRequest,
    network: GetTransactionsByPaymentCredentialsNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> ErrorResponse | list[CredentialTransactionsDto] | None:
    """List transactions for many payment credentials in one call

     Distinct transactions touching any address under each of up to 25 payment credentials, newest first,
    within an optional slot window. The limit applies PER CREDENTIAL, not to the response as a whole, so
    one busy credential cannot crowd the others out of the batch. Every requested credential appears in
    the response, in request order, with an empty transactions array when it has no history in the
    window. Served by cardano-db-sync direct SQL where a db-sync datasource is configured for the
    network, and by YACI elsewhere. On the db-sync path the whole batch is ONE query, so it is bounded
    by one query timeout rather than one per credential; a batch containing a credential busy enough to
    exceed that timeout returns 504 for the whole batch, so split such a credential into its own
    request.

    Args:
        network (GetTransactionsByPaymentCredentialsNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        limit (int | Unset):  Default: 50.
        body (BulkCredentialsRequest): Bulk payment-credential lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[CredentialTransactionsDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
            from_slot=from_slot,
            to_slot=to_slot,
            limit=limit,
        )
    ).parsed
