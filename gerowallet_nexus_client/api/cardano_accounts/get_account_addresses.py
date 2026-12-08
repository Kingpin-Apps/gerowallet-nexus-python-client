from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_address_dto import AccountAddressDto
from ...models.error_response import ErrorResponse
from ...models.get_account_addresses_network import GetAccountAddressesNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    network: GetAccountAddressesNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/account/{stake_address}/addresses".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AccountAddressDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AccountAddressDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AccountAddressDto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAddressesNetwork | Unset = UNSET,
) -> Response[AccountAddressDto | ErrorResponse]:
    """List the addresses under a Cardano stake account

     Get all addresses associated with a specific Cardano stake account. Returns a list of payment
    addresses that have been used or are currently associated with this stake account.

    Args:
        stake_address (str):
        network (GetAccountAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAddressDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAddressesNetwork | Unset = UNSET,
) -> AccountAddressDto | ErrorResponse | None:
    """List the addresses under a Cardano stake account

     Get all addresses associated with a specific Cardano stake account. Returns a list of payment
    addresses that have been used or are currently associated with this stake account.

    Args:
        stake_address (str):
        network (GetAccountAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAddressDto | ErrorResponse
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAddressesNetwork | Unset = UNSET,
) -> Response[AccountAddressDto | ErrorResponse]:
    """List the addresses under a Cardano stake account

     Get all addresses associated with a specific Cardano stake account. Returns a list of payment
    addresses that have been used or are currently associated with this stake account.

    Args:
        stake_address (str):
        network (GetAccountAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAddressDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAddressesNetwork | Unset = UNSET,
) -> AccountAddressDto | ErrorResponse | None:
    """List the addresses under a Cardano stake account

     Get all addresses associated with a specific Cardano stake account. Returns a list of payment
    addresses that have been used or are currently associated with this stake account.

    Args:
        stake_address (str):
        network (GetAccountAddressesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAddressDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            network=network,
        )
    ).parsed
