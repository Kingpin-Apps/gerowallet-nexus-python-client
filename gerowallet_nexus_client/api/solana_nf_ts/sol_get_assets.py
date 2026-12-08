from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_assets_network import SolGetAssetsNetwork
from ...models.solana_assets_dto import SolanaAssetsDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: SolGetAssetsNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/addresses/{address}/assets".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaAssetsDto | None:
    if response.status_code == 200:
        response_200 = SolanaAssetsDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[SolanaAssetsDto]:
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
    network: SolGetAssetsNetwork | Unset = UNSET,
) -> Response[SolanaAssetsDto]:
    """List compressed and Core NFTs

     The address's compressed NFTs (Bubblegum) and Metaplex Core assets from the DAS index, burnt ones
    left out. Token NFTs are token accounts (see /tokens and /nfts/metadata), not listed here. A
    collection is listed only when verified. Every string is third-party text. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaAssetsDto]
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
    network: SolGetAssetsNetwork | Unset = UNSET,
) -> SolanaAssetsDto | None:
    """List compressed and Core NFTs

     The address's compressed NFTs (Bubblegum) and Metaplex Core assets from the DAS index, burnt ones
    left out. Token NFTs are token accounts (see /tokens and /nfts/metadata), not listed here. A
    collection is listed only when verified. Every string is third-party text. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaAssetsDto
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
    network: SolGetAssetsNetwork | Unset = UNSET,
) -> Response[SolanaAssetsDto]:
    """List compressed and Core NFTs

     The address's compressed NFTs (Bubblegum) and Metaplex Core assets from the DAS index, burnt ones
    left out. Token NFTs are token accounts (see /tokens and /nfts/metadata), not listed here. A
    collection is listed only when verified. Every string is third-party text. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaAssetsDto]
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
    network: SolGetAssetsNetwork | Unset = UNSET,
) -> SolanaAssetsDto | None:
    """List compressed and Core NFTs

     The address's compressed NFTs (Bubblegum) and Metaplex Core assets from the DAS index, burnt ones
    left out. Token NFTs are token accounts (see /tokens and /nfts/metadata), not listed here. A
    collection is listed only when verified. Every string is third-party text. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaAssetsDto
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
        )
    ).parsed
