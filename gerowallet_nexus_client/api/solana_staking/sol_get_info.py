from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_info_network import SolGetInfoNetwork
from ...models.solana_stake_info_dto import SolanaStakeInfoDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: SolGetInfoNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/stake/info",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaStakeInfoDto | None:
    if response.status_code == 200:
        response_200 = SolanaStakeInfoDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[SolanaStakeInfoDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetInfoNetwork | Unset = UNSET,
) -> Response[SolanaStakeInfoDto]:
    """Get epoch and staking minimums

     Current epoch and its progress, the stake program's minimum delegation and the rent-exempt reserve
    of a stake account (lamports, decimal strings). Cached 30 seconds.

    Args:
        network (SolGetInfoNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaStakeInfoDto]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetInfoNetwork | Unset = UNSET,
) -> SolanaStakeInfoDto | None:
    """Get epoch and staking minimums

     Current epoch and its progress, the stake program's minimum delegation and the rent-exempt reserve
    of a stake account (lamports, decimal strings). Cached 30 seconds.

    Args:
        network (SolGetInfoNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaStakeInfoDto
    """

    return sync_detailed(
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetInfoNetwork | Unset = UNSET,
) -> Response[SolanaStakeInfoDto]:
    """Get epoch and staking minimums

     Current epoch and its progress, the stake program's minimum delegation and the rent-exempt reserve
    of a stake account (lamports, decimal strings). Cached 30 seconds.

    Args:
        network (SolGetInfoNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaStakeInfoDto]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetInfoNetwork | Unset = UNSET,
) -> SolanaStakeInfoDto | None:
    """Get epoch and staking minimums

     Current epoch and its progress, the stake program's minimum delegation and the rent-exempt reserve
    of a stake account (lamports, decimal strings). Cached 30 seconds.

    Args:
        network (SolGetInfoNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaStakeInfoDto
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
        )
    ).parsed
