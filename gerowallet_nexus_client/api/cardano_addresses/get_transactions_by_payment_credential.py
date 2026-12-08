from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.credential_transaction_dto import CredentialTransactionDto
from ...models.error_response import ErrorResponse
from ...models.get_transactions_by_payment_credential_network import GetTransactionsByPaymentCredentialNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    credential: str,
    *,
    network: GetTransactionsByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["fromSlot"] = from_slot

    params["toSlot"] = to_slot

    params["page"] = page

    params["pageSize"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/addresses/cred/{credential}/transactions".format(
            credential=quote(str(credential), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[CredentialTransactionDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CredentialTransactionDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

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
) -> Response[ErrorResponse | list[CredentialTransactionDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionsByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[CredentialTransactionDto]]:
    """List transactions for a payment credential

     Distinct transactions touching any address under the payment credential, within an optional slot
    window, newest first. Served by cardano-db-sync direct SQL where a db-sync datasource is configured
    for the network, and by the provider chain elsewhere. Cost scales with the credential's TOTAL
    lifetime output count, not with the page size and not with the slot window: measured on mainnet at
    840ms cold for a credential with 1,468 outputs. A credential an order of magnitude busier exceeds
    the chain-database read query timeout (10 seconds by default) and returns 504. Narrowing the slot
    window does not help: the db-sync query applies the window after the join, so a narrower window
    costs the same as a wide one. A dedicated index is the fix, and is not in place yet.

    Args:
        credential (str):
        network (GetTransactionsByPaymentCredentialNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[CredentialTransactionDto]]
    """

    kwargs = _get_kwargs(
        credential=credential,
        network=network,
        from_slot=from_slot,
        to_slot=to_slot,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionsByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[CredentialTransactionDto] | None:
    """List transactions for a payment credential

     Distinct transactions touching any address under the payment credential, within an optional slot
    window, newest first. Served by cardano-db-sync direct SQL where a db-sync datasource is configured
    for the network, and by the provider chain elsewhere. Cost scales with the credential's TOTAL
    lifetime output count, not with the page size and not with the slot window: measured on mainnet at
    840ms cold for a credential with 1,468 outputs. A credential an order of magnitude busier exceeds
    the chain-database read query timeout (10 seconds by default) and returns 504. Narrowing the slot
    window does not help: the db-sync query applies the window after the join, so a narrower window
    costs the same as a wide one. A dedicated index is the fix, and is not in place yet.

    Args:
        credential (str):
        network (GetTransactionsByPaymentCredentialNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[CredentialTransactionDto]
    """

    return sync_detailed(
        credential=credential,
        client=client,
        network=network,
        from_slot=from_slot,
        to_slot=to_slot,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionsByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[CredentialTransactionDto]]:
    """List transactions for a payment credential

     Distinct transactions touching any address under the payment credential, within an optional slot
    window, newest first. Served by cardano-db-sync direct SQL where a db-sync datasource is configured
    for the network, and by the provider chain elsewhere. Cost scales with the credential's TOTAL
    lifetime output count, not with the page size and not with the slot window: measured on mainnet at
    840ms cold for a credential with 1,468 outputs. A credential an order of magnitude busier exceeds
    the chain-database read query timeout (10 seconds by default) and returns 504. Narrowing the slot
    window does not help: the db-sync query applies the window after the join, so a narrower window
    costs the same as a wide one. A dedicated index is the fix, and is not in place yet.

    Args:
        credential (str):
        network (GetTransactionsByPaymentCredentialNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[CredentialTransactionDto]]
    """

    kwargs = _get_kwargs(
        credential=credential,
        network=network,
        from_slot=from_slot,
        to_slot=to_slot,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetTransactionsByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[CredentialTransactionDto] | None:
    """List transactions for a payment credential

     Distinct transactions touching any address under the payment credential, within an optional slot
    window, newest first. Served by cardano-db-sync direct SQL where a db-sync datasource is configured
    for the network, and by the provider chain elsewhere. Cost scales with the credential's TOTAL
    lifetime output count, not with the page size and not with the slot window: measured on mainnet at
    840ms cold for a credential with 1,468 outputs. A credential an order of magnitude busier exceeds
    the chain-database read query timeout (10 seconds by default) and returns 504. Narrowing the slot
    window does not help: the db-sync query applies the window after the join, so a narrower window
    costs the same as a wide one. A dedicated index is the fix, and is not in place yet.

    Args:
        credential (str):
        network (GetTransactionsByPaymentCredentialNetwork | Unset): Accepts either the value
            listed here (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is
            case-insensitive. Omit it and the network is taken from the API key. A value that
            disagrees with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[CredentialTransactionDto]
    """

    return (
        await asyncio_detailed(
            credential=credential,
            client=client,
            network=network,
            from_slot=from_slot,
            to_slot=to_slot,
            page=page,
            page_size=page_size,
        )
    ).parsed
