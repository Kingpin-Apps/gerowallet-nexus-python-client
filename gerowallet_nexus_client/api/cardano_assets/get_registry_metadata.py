from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_registry_metadata_network import GetRegistryMetadataNetwork
from ...models.registry_metadata_request import RegistryMetadataRequest
from ...models.registry_metadata_response import RegistryMetadataResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RegistryMetadataRequest,
    network: GetRegistryMetadataNetwork | Unset = UNSET,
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
        "url": "/api/assets/registry-metadata",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | RegistryMetadataResponse | None:
    if response.status_code == 200:
        response_200 = RegistryMetadataResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | RegistryMetadataResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RegistryMetadataRequest,
    network: GetRegistryMetadataNetwork | Unset = UNSET,
) -> Response[ErrorResponse | RegistryMetadataResponse]:
    """Look up token registry metadata for many assets

     Look up token-registry metadata (name/ticker/decimals/description) for a batch of asset subjects,
    proxied to nexus-token-registry for the network resolved for this request (same ?network= / API-key
    resolution as every other Cardano endpoint — this is a single multi-network deployment, not a per-
    network one). Non-Cardano networks return an empty result.

    Args:
        network (GetRegistryMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (RegistryMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RegistryMetadataResponse]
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
    body: RegistryMetadataRequest,
    network: GetRegistryMetadataNetwork | Unset = UNSET,
) -> ErrorResponse | RegistryMetadataResponse | None:
    """Look up token registry metadata for many assets

     Look up token-registry metadata (name/ticker/decimals/description) for a batch of asset subjects,
    proxied to nexus-token-registry for the network resolved for this request (same ?network= / API-key
    resolution as every other Cardano endpoint — this is a single multi-network deployment, not a per-
    network one). Non-Cardano networks return an empty result.

    Args:
        network (GetRegistryMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (RegistryMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RegistryMetadataResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RegistryMetadataRequest,
    network: GetRegistryMetadataNetwork | Unset = UNSET,
) -> Response[ErrorResponse | RegistryMetadataResponse]:
    """Look up token registry metadata for many assets

     Look up token-registry metadata (name/ticker/decimals/description) for a batch of asset subjects,
    proxied to nexus-token-registry for the network resolved for this request (same ?network= / API-key
    resolution as every other Cardano endpoint — this is a single multi-network deployment, not a per-
    network one). Non-Cardano networks return an empty result.

    Args:
        network (GetRegistryMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (RegistryMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RegistryMetadataResponse]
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
    body: RegistryMetadataRequest,
    network: GetRegistryMetadataNetwork | Unset = UNSET,
) -> ErrorResponse | RegistryMetadataResponse | None:
    """Look up token registry metadata for many assets

     Look up token-registry metadata (name/ticker/decimals/description) for a batch of asset subjects,
    proxied to nexus-token-registry for the network resolved for this request (same ?network= / API-key
    resolution as every other Cardano endpoint — this is a single multi-network deployment, not a per-
    network one). Non-Cardano networks return an empty result.

    Args:
        network (GetRegistryMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (RegistryMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RegistryMetadataResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
