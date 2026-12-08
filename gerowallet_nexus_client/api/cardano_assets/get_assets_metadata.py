from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bulk_asset_metadata_request import BulkAssetMetadataRequest
from ...models.bulk_asset_metadata_response_dto import BulkAssetMetadataResponseDto
from ...models.error_response import ErrorResponse
from ...models.get_assets_metadata_network import GetAssetsMetadataNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BulkAssetMetadataRequest,
    network: GetAssetsMetadataNetwork | Unset = UNSET,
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
        "url": "/api/assets/metadata",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BulkAssetMetadataResponseDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BulkAssetMetadataResponseDto.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BulkAssetMetadataResponseDto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkAssetMetadataRequest,
    network: GetAssetsMetadataNetwork | Unset = UNSET,
) -> Response[BulkAssetMetadataResponseDto | ErrorResponse]:
    """Get the metadata of many native assets in one call

     Resolve the metadata of up to 100 assets in one call. Every requested unit is a key of the
    response's data object, in request order and in your own spelling; a unit that is unknown or has
    none of the three kinds of metadata maps to null rather than being dropped, so the response can be
    read against the request without re-deriving it. onchainMetadata is only the asset's own CIP-25
    entry from label 721 of its minting transaction, not the whole label-721 body, and it is an object.
    This differs from detailedInfo's onchainMetadata, which is the whole minting-transaction metadata as
    JSON text. cip68Metadata is the CIP-68 reference datum's metadata map decoded to JSON: byte strings
    become UTF-8 text where they are valid UTF-8, otherwise they stay hex, and chunked lists stay
    arrays. cip68Version is the datum's version field. metadata is the token-registry entry, the same
    object detailedInfo returns as metadata. Served by one Koios asset_info call, because yaci-store
    indexes no asset metadata. Works on mainnet, preprod and preview.

    Args:
        network (GetAssetsMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAssetMetadataRequest): Bulk asset metadata request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkAssetMetadataResponseDto | ErrorResponse]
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
    body: BulkAssetMetadataRequest,
    network: GetAssetsMetadataNetwork | Unset = UNSET,
) -> BulkAssetMetadataResponseDto | ErrorResponse | None:
    """Get the metadata of many native assets in one call

     Resolve the metadata of up to 100 assets in one call. Every requested unit is a key of the
    response's data object, in request order and in your own spelling; a unit that is unknown or has
    none of the three kinds of metadata maps to null rather than being dropped, so the response can be
    read against the request without re-deriving it. onchainMetadata is only the asset's own CIP-25
    entry from label 721 of its minting transaction, not the whole label-721 body, and it is an object.
    This differs from detailedInfo's onchainMetadata, which is the whole minting-transaction metadata as
    JSON text. cip68Metadata is the CIP-68 reference datum's metadata map decoded to JSON: byte strings
    become UTF-8 text where they are valid UTF-8, otherwise they stay hex, and chunked lists stay
    arrays. cip68Version is the datum's version field. metadata is the token-registry entry, the same
    object detailedInfo returns as metadata. Served by one Koios asset_info call, because yaci-store
    indexes no asset metadata. Works on mainnet, preprod and preview.

    Args:
        network (GetAssetsMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAssetMetadataRequest): Bulk asset metadata request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkAssetMetadataResponseDto | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkAssetMetadataRequest,
    network: GetAssetsMetadataNetwork | Unset = UNSET,
) -> Response[BulkAssetMetadataResponseDto | ErrorResponse]:
    """Get the metadata of many native assets in one call

     Resolve the metadata of up to 100 assets in one call. Every requested unit is a key of the
    response's data object, in request order and in your own spelling; a unit that is unknown or has
    none of the three kinds of metadata maps to null rather than being dropped, so the response can be
    read against the request without re-deriving it. onchainMetadata is only the asset's own CIP-25
    entry from label 721 of its minting transaction, not the whole label-721 body, and it is an object.
    This differs from detailedInfo's onchainMetadata, which is the whole minting-transaction metadata as
    JSON text. cip68Metadata is the CIP-68 reference datum's metadata map decoded to JSON: byte strings
    become UTF-8 text where they are valid UTF-8, otherwise they stay hex, and chunked lists stay
    arrays. cip68Version is the datum's version field. metadata is the token-registry entry, the same
    object detailedInfo returns as metadata. Served by one Koios asset_info call, because yaci-store
    indexes no asset metadata. Works on mainnet, preprod and preview.

    Args:
        network (GetAssetsMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAssetMetadataRequest): Bulk asset metadata request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkAssetMetadataResponseDto | ErrorResponse]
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
    body: BulkAssetMetadataRequest,
    network: GetAssetsMetadataNetwork | Unset = UNSET,
) -> BulkAssetMetadataResponseDto | ErrorResponse | None:
    """Get the metadata of many native assets in one call

     Resolve the metadata of up to 100 assets in one call. Every requested unit is a key of the
    response's data object, in request order and in your own spelling; a unit that is unknown or has
    none of the three kinds of metadata maps to null rather than being dropped, so the response can be
    read against the request without re-deriving it. onchainMetadata is only the asset's own CIP-25
    entry from label 721 of its minting transaction, not the whole label-721 body, and it is an object.
    This differs from detailedInfo's onchainMetadata, which is the whole minting-transaction metadata as
    JSON text. cip68Metadata is the CIP-68 reference datum's metadata map decoded to JSON: byte strings
    become UTF-8 text where they are valid UTF-8, otherwise they stay hex, and chunked lists stay
    arrays. cip68Version is the datum's version field. metadata is the token-registry entry, the same
    object detailedInfo returns as metadata. Served by one Koios asset_info call, because yaci-store
    indexes no asset metadata. Works on mainnet, preprod and preview.

    Args:
        network (GetAssetsMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkAssetMetadataRequest): Bulk asset metadata request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkAssetMetadataResponseDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
