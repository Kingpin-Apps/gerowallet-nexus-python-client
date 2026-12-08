from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_stakes_network import SolGetStakesNetwork
from ...models.solana_stakes_dto import SolanaStakesDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address: str,
    *,
    network: SolGetStakesNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/addresses/{address}/stakes".format(
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaStakesDto | None:
    if response.status_code == 200:
        response_200 = SolanaStakesDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[SolanaStakesDto]:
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
    network: SolGetStakesNetwork | Unset = UNSET,
) -> Response[SolanaStakesDto]:
    """List stake accounts

     Stake accounts whose withdrawer or staker is the address, largest first, with their state this epoch
    (activating, active, deactivating, inactive or initialized), the active, activating and deactivating
    amounts computed from the StakeHistory sysvar, and what a Withdraw may take now. Amounts are
    lamports as decimal strings. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetStakesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaStakesDto]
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
    network: SolGetStakesNetwork | Unset = UNSET,
) -> SolanaStakesDto | None:
    """List stake accounts

     Stake accounts whose withdrawer or staker is the address, largest first, with their state this epoch
    (activating, active, deactivating, inactive or initialized), the active, activating and deactivating
    amounts computed from the StakeHistory sysvar, and what a Withdraw may take now. Amounts are
    lamports as decimal strings. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetStakesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaStakesDto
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
    network: SolGetStakesNetwork | Unset = UNSET,
) -> Response[SolanaStakesDto]:
    """List stake accounts

     Stake accounts whose withdrawer or staker is the address, largest first, with their state this epoch
    (activating, active, deactivating, inactive or initialized), the active, activating and deactivating
    amounts computed from the StakeHistory sysvar, and what a Withdraw may take now. Amounts are
    lamports as decimal strings. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetStakesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaStakesDto]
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
    network: SolGetStakesNetwork | Unset = UNSET,
) -> SolanaStakesDto | None:
    """List stake accounts

     Stake accounts whose withdrawer or staker is the address, largest first, with their state this epoch
    (activating, active, deactivating, inactive or initialized), the active, activating and deactivating
    amounts computed from the StakeHistory sysvar, and what a Withdraw may take now. Amounts are
    lamports as decimal strings. Cached 30 seconds.

    Args:
        address (str):
        network (SolGetStakesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaStakesDto
    """

    return (
        await asyncio_detailed(
            address=address,
            client=client,
            network=network,
        )
    ).parsed
