from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_asset_nft_address_network import GetAssetNftAddressNetwork
from ...models.payment_address_dto import PaymentAddressDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetAssetNftAddressNetwork | Unset = UNSET,
    asset_policy: str,
    asset_name: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["assetPolicy"] = asset_policy

    params["assetName"] = asset_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/assets/nft-address",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PaymentAddressDto | None:
    if response.status_code == 200:
        response_200 = PaymentAddressDto.from_dict(response.json())

        return response_200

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
) -> Response[ErrorResponse | PaymentAddressDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetNftAddressNetwork | Unset = UNSET,
    asset_policy: str,
    asset_name: str,
) -> Response[ErrorResponse | PaymentAddressDto]:
    """Find the address that holds an NFT

     Get the address where specified NFT currently reside on.

    Args:
        network (GetAssetNftAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        asset_policy (str):
        asset_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PaymentAddressDto]
    """

    kwargs = _get_kwargs(
        network=network,
        asset_policy=asset_policy,
        asset_name=asset_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetNftAddressNetwork | Unset = UNSET,
    asset_policy: str,
    asset_name: str,
) -> ErrorResponse | PaymentAddressDto | None:
    """Find the address that holds an NFT

     Get the address where specified NFT currently reside on.

    Args:
        network (GetAssetNftAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        asset_policy (str):
        asset_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PaymentAddressDto
    """

    return sync_detailed(
        client=client,
        network=network,
        asset_policy=asset_policy,
        asset_name=asset_name,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetNftAddressNetwork | Unset = UNSET,
    asset_policy: str,
    asset_name: str,
) -> Response[ErrorResponse | PaymentAddressDto]:
    """Find the address that holds an NFT

     Get the address where specified NFT currently reside on.

    Args:
        network (GetAssetNftAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        asset_policy (str):
        asset_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PaymentAddressDto]
    """

    kwargs = _get_kwargs(
        network=network,
        asset_policy=asset_policy,
        asset_name=asset_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetNftAddressNetwork | Unset = UNSET,
    asset_policy: str,
    asset_name: str,
) -> ErrorResponse | PaymentAddressDto | None:
    """Find the address that holds an NFT

     Get the address where specified NFT currently reside on.

    Args:
        network (GetAssetNftAddressNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        asset_policy (str):
        asset_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PaymentAddressDto
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            asset_policy=asset_policy,
            asset_name=asset_name,
        )
    ).parsed
