from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_transfer_network import SolGetTransferNetwork
from ...models.solana_asset_transfer_dto import SolanaAssetTransferDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    network: SolGetTransferNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/assets/{id}/transfer".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> SolanaAssetTransferDto | None:
    if response.status_code == 200:
        response_200 = SolanaAssetTransferDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SolanaAssetTransferDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransferNetwork | Unset = UNSET,
) -> Response[SolanaAssetTransferDto]:
    """Get transfer inputs for a compressed or Core NFT

     Read fresh, never cached. Compressed: owner, delegate, data and creator hashes, nonce, index, the
    tree's current root and Bubblegum version, and the proof already trimmed to what the tree's canopy
    does not hold. Core: owner and collection, read from the asset account on chain.

    Args:
        id (str):
        network (SolGetTransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaAssetTransferDto]
    """

    kwargs = _get_kwargs(
        id=id,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransferNetwork | Unset = UNSET,
) -> SolanaAssetTransferDto | None:
    """Get transfer inputs for a compressed or Core NFT

     Read fresh, never cached. Compressed: owner, delegate, data and creator hashes, nonce, index, the
    tree's current root and Bubblegum version, and the proof already trimmed to what the tree's canopy
    does not hold. Core: owner and collection, read from the asset account on chain.

    Args:
        id (str):
        network (SolGetTransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaAssetTransferDto
    """

    return sync_detailed(
        id=id,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransferNetwork | Unset = UNSET,
) -> Response[SolanaAssetTransferDto]:
    """Get transfer inputs for a compressed or Core NFT

     Read fresh, never cached. Compressed: owner, delegate, data and creator hashes, nonce, index, the
    tree's current root and Bubblegum version, and the proof already trimmed to what the tree's canopy
    does not hold. Core: owner and collection, read from the asset account on chain.

    Args:
        id (str):
        network (SolGetTransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaAssetTransferDto]
    """

    kwargs = _get_kwargs(
        id=id,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    network: SolGetTransferNetwork | Unset = UNSET,
) -> SolanaAssetTransferDto | None:
    """Get transfer inputs for a compressed or Core NFT

     Read fresh, never cached. Compressed: owner, delegate, data and creator hashes, nonce, index, the
    tree's current root and Bubblegum version, and the proof already trimmed to what the tree's canopy
    does not hold. Core: owner and collection, read from the asset account on chain.

    Args:
        id (str):
        network (SolGetTransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaAssetTransferDto
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            network=network,
        )
    ).parsed
