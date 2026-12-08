from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_metadata_network import SolGetMetadataNetwork
from ...models.solana_nft_metadata_dto import SolanaNftMetadataDto
from ...models.solana_nft_metadata_request import SolanaNftMetadataRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SolanaNftMetadataRequest,
    network: SolGetMetadataNetwork | Unset = UNSET,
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
        "url": "/api/sol/nfts/metadata",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaNftMetadataDto | None:
    if response.status_code == 200:
        response_200 = SolanaNftMetadataDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SolanaNftMetadataDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaNftMetadataRequest,
    network: SolGetMetadataNetwork | Unset = UNSET,
) -> Response[SolanaNftMetadataDto]:
    """Get NFT metadata

     Up to 50 mints, answered in the order requested. A mint is an NFT when it is an SPL Token or
    Token-2022 mint with 0 decimals and a supply of 1; any other mint comes back with `nft: false` and
    nothing else. For an NFT: name, symbol, uri, collection (with its verified flag), standard
    (including programmableNonFungible) and royalty from the Metaplex metadata account (or a Token-2022
    mint's metadata extension), and image, animation, description and up to 32 attributes from the off-
    chain JSON, read through an SSRF-guarded client. Every string is third-party text. Results are
    cached for 6 hours; an NFT whose JSON could not be read is retried after 10 minutes.

    Args:
        network (SolGetMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaNftMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaNftMetadataDto]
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
    body: SolanaNftMetadataRequest,
    network: SolGetMetadataNetwork | Unset = UNSET,
) -> SolanaNftMetadataDto | None:
    """Get NFT metadata

     Up to 50 mints, answered in the order requested. A mint is an NFT when it is an SPL Token or
    Token-2022 mint with 0 decimals and a supply of 1; any other mint comes back with `nft: false` and
    nothing else. For an NFT: name, symbol, uri, collection (with its verified flag), standard
    (including programmableNonFungible) and royalty from the Metaplex metadata account (or a Token-2022
    mint's metadata extension), and image, animation, description and up to 32 attributes from the off-
    chain JSON, read through an SSRF-guarded client. Every string is third-party text. Results are
    cached for 6 hours; an NFT whose JSON could not be read is retried after 10 minutes.

    Args:
        network (SolGetMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaNftMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaNftMetadataDto
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaNftMetadataRequest,
    network: SolGetMetadataNetwork | Unset = UNSET,
) -> Response[SolanaNftMetadataDto]:
    """Get NFT metadata

     Up to 50 mints, answered in the order requested. A mint is an NFT when it is an SPL Token or
    Token-2022 mint with 0 decimals and a supply of 1; any other mint comes back with `nft: false` and
    nothing else. For an NFT: name, symbol, uri, collection (with its verified flag), standard
    (including programmableNonFungible) and royalty from the Metaplex metadata account (or a Token-2022
    mint's metadata extension), and image, animation, description and up to 32 attributes from the off-
    chain JSON, read through an SSRF-guarded client. Every string is third-party text. Results are
    cached for 6 hours; an NFT whose JSON could not be read is retried after 10 minutes.

    Args:
        network (SolGetMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaNftMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaNftMetadataDto]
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
    body: SolanaNftMetadataRequest,
    network: SolGetMetadataNetwork | Unset = UNSET,
) -> SolanaNftMetadataDto | None:
    """Get NFT metadata

     Up to 50 mints, answered in the order requested. A mint is an NFT when it is an SPL Token or
    Token-2022 mint with 0 decimals and a supply of 1; any other mint comes back with `nft: false` and
    nothing else. For an NFT: name, symbol, uri, collection (with its verified flag), standard
    (including programmableNonFungible) and royalty from the Metaplex metadata account (or a Token-2022
    mint's metadata extension), and image, animation, description and up to 32 attributes from the off-
    chain JSON, read through an SSRF-guarded client. Every string is third-party text. Results are
    cached for 6 hours; an NFT whose JSON could not be read is retried after 10 minutes.

    Args:
        network (SolGetMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaNftMetadataRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaNftMetadataDto
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
