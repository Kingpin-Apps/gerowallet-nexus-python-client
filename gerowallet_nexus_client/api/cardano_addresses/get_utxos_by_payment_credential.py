from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_utxo_dto import AddressUtxoDto
from ...models.error_response import ErrorResponse
from ...models.get_utxos_by_payment_credential_network import GetUtxosByPaymentCredentialNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    credential: str,
    *,
    network: GetUtxosByPaymentCredentialNetwork | Unset = UNSET,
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
        "url": "/api/addresses/cred/{credential}/utxos".format(
            credential=quote(str(credential), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[AddressUtxoDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AddressUtxoDto.from_dict(response_200_item_data)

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
) -> Response[ErrorResponse | list[AddressUtxoDto]]:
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
    network: GetUtxosByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[AddressUtxoDto]]:
    """Get all UTxOs for a payment credential

     All unspent UTxOs whose owner payment credential matches, optionally filtered to a slot window
    (fromSlot / toSlot filter by the UTxO creation slot). Served by cardano-db-sync direct SQL where a
    db-sync datasource is configured for the network, and by the provider chain (YACI direct SQL)
    elsewhere. Identical response shape either way. db-sync maintains a consumed flag per output, so the
    unspent set is an indexed predicate there and an anti-join over the credential's whole output
    history on YACI: measured on mainnet at 27ms against 22.8 seconds for the same 862 UTxOs.

    Args:
        credential (str):
        network (GetUtxosByPaymentCredentialNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressUtxoDto]]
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
    network: GetUtxosByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[AddressUtxoDto] | None:
    """Get all UTxOs for a payment credential

     All unspent UTxOs whose owner payment credential matches, optionally filtered to a slot window
    (fromSlot / toSlot filter by the UTxO creation slot). Served by cardano-db-sync direct SQL where a
    db-sync datasource is configured for the network, and by the provider chain (YACI direct SQL)
    elsewhere. Identical response shape either way. db-sync maintains a consumed flag per output, so the
    unspent set is an indexed predicate there and an anti-join over the credential's whole output
    history on YACI: measured on mainnet at 27ms against 22.8 seconds for the same 862 UTxOs.

    Args:
        credential (str):
        network (GetUtxosByPaymentCredentialNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressUtxoDto]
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
    network: GetUtxosByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[AddressUtxoDto]]:
    """Get all UTxOs for a payment credential

     All unspent UTxOs whose owner payment credential matches, optionally filtered to a slot window
    (fromSlot / toSlot filter by the UTxO creation slot). Served by cardano-db-sync direct SQL where a
    db-sync datasource is configured for the network, and by the provider chain (YACI direct SQL)
    elsewhere. Identical response shape either way. db-sync maintains a consumed flag per output, so the
    unspent set is an indexed predicate there and an anti-join over the credential's whole output
    history on YACI: measured on mainnet at 27ms against 22.8 seconds for the same 862 UTxOs.

    Args:
        credential (str):
        network (GetUtxosByPaymentCredentialNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AddressUtxoDto]]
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
    network: GetUtxosByPaymentCredentialNetwork | Unset = UNSET,
    from_slot: int | Unset = UNSET,
    to_slot: int | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[AddressUtxoDto] | None:
    """Get all UTxOs for a payment credential

     All unspent UTxOs whose owner payment credential matches, optionally filtered to a slot window
    (fromSlot / toSlot filter by the UTxO creation slot). Served by cardano-db-sync direct SQL where a
    db-sync datasource is configured for the network, and by the provider chain (YACI direct SQL)
    elsewhere. Identical response shape either way. db-sync maintains a consumed flag per output, so the
    unspent set is an indexed predicate there and an anti-join over the credential's whole output
    history on YACI: measured on mainnet at 27ms against 22.8 seconds for the same 862 UTxOs.

    Args:
        credential (str):
        network (GetUtxosByPaymentCredentialNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        from_slot (int | Unset):
        to_slot (int | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AddressUtxoDto]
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
