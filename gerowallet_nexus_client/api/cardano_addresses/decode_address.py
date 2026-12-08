from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_decode_dto import AddressDecodeDto
from ...models.decode_address_network import DecodeAddressNetwork
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: DecodeAddressNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/addresses/decode/{address}".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AddressDecodeDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AddressDecodeDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AddressDecodeDto | ErrorResponse]:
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
    network: DecodeAddressNetwork | Unset = UNSET,
) -> Response[AddressDecodeDto | ErrorResponse]:
    """Decode a Cardano address into its credentials

     Splits a Cardano address into its structural parts: era, network, type and the payment / stake
    credentials. Accepts Shelley-era bech32 (addr1, addr_test1, stake1, stake_test1) and Byron-era
    base58 (Ddz, Ae2). This is pure computation on the address string, with no chain lookup: the network
    query parameter is accepted for consistency with the rest of the API and ignored, and the reported
    network is the one the address itself encodes. Byron addresses report era and type 'byron' with no
    credentials, because their spending data is a CBOR-enveloped key hash rather than a Shelley
    credential, and with no network: Byron encodes it as an optional protocol-magic attribute inside
    that envelope, which is not parsed here, so the field is omitted rather than guessed. Pointer
    addresses report the payment credential only; the (slot, txIndex, certIndex) pointer target is not
    resolved.

    Args:
        address (str):
        network (DecodeAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressDecodeDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: DecodeAddressNetwork | Unset = UNSET,
) -> AddressDecodeDto | ErrorResponse | None:
    """Decode a Cardano address into its credentials

     Splits a Cardano address into its structural parts: era, network, type and the payment / stake
    credentials. Accepts Shelley-era bech32 (addr1, addr_test1, stake1, stake_test1) and Byron-era
    base58 (Ddz, Ae2). This is pure computation on the address string, with no chain lookup: the network
    query parameter is accepted for consistency with the rest of the API and ignored, and the reported
    network is the one the address itself encodes. Byron addresses report era and type 'byron' with no
    credentials, because their spending data is a CBOR-enveloped key hash rather than a Shelley
    credential, and with no network: Byron encodes it as an optional protocol-magic attribute inside
    that envelope, which is not parsed here, so the field is omitted rather than guessed. Pointer
    addresses report the payment credential only; the (slot, txIndex, certIndex) pointer target is not
    resolved.

    Args:
        address (str):
        network (DecodeAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressDecodeDto | ErrorResponse
    """

    return sync_detailed(
        address=address,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: DecodeAddressNetwork | Unset = UNSET,
) -> Response[AddressDecodeDto | ErrorResponse]:
    """Decode a Cardano address into its credentials

     Splits a Cardano address into its structural parts: era, network, type and the payment / stake
    credentials. Accepts Shelley-era bech32 (addr1, addr_test1, stake1, stake_test1) and Byron-era
    base58 (Ddz, Ae2). This is pure computation on the address string, with no chain lookup: the network
    query parameter is accepted for consistency with the rest of the API and ignored, and the reported
    network is the one the address itself encodes. Byron addresses report era and type 'byron' with no
    credentials, because their spending data is a CBOR-enveloped key hash rather than a Shelley
    credential, and with no network: Byron encodes it as an optional protocol-magic attribute inside
    that envelope, which is not parsed here, so the field is omitted rather than guessed. Pointer
    addresses report the payment credential only; the (slot, txIndex, certIndex) pointer target is not
    resolved.

    Args:
        address (str):
        network (DecodeAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressDecodeDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        address=address,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address: str,
    *,
    client: AuthenticatedClient | Client,
    network: DecodeAddressNetwork | Unset = UNSET,
) -> AddressDecodeDto | ErrorResponse | None:
    """Decode a Cardano address into its credentials

     Splits a Cardano address into its structural parts: era, network, type and the payment / stake
    credentials. Accepts Shelley-era bech32 (addr1, addr_test1, stake1, stake_test1) and Byron-era
    base58 (Ddz, Ae2). This is pure computation on the address string, with no chain lookup: the network
    query parameter is accepted for consistency with the rest of the API and ignored, and the reported
    network is the one the address itself encodes. Byron addresses report era and type 'byron' with no
    credentials, because their spending data is a CBOR-enveloped key hash rather than a Shelley
    credential, and with no network: Byron encodes it as an optional protocol-magic attribute inside
    that envelope, which is not parsed here, so the field is omitted rather than guessed. Pointer
    addresses report the payment credential only; the (slot, txIndex, certIndex) pointer target is not
    resolved.

    Args:
        address (str):
        network (DecodeAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressDecodeDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
        )
    ).parsed
