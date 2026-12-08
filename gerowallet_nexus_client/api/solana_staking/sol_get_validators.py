from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_get_validators_network import SolGetValidatorsNetwork
from ...models.solana_validators_dto import SolanaValidatorsDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: SolGetValidatorsNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/sol/validators",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaValidatorsDto | None:
    if response.status_code == 200:
        response_200 = SolanaValidatorsDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SolanaValidatorsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetValidatorsNetwork | Unset = UNSET,
) -> Response[SolanaValidatorsDto]:
    """List validators

     Voting validators, and delinquent ones that still hold stake, most stake first: vote account,
    identity, commission, active stake, last epoch's vote credits, and the name, website and icon the
    validator published (self-declared third-party text; https links only). Cached 10 minutes.

    Args:
        network (SolGetValidatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaValidatorsDto]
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
    network: SolGetValidatorsNetwork | Unset = UNSET,
) -> SolanaValidatorsDto | None:
    """List validators

     Voting validators, and delinquent ones that still hold stake, most stake first: vote account,
    identity, commission, active stake, last epoch's vote credits, and the name, website and icon the
    validator published (self-declared third-party text; https links only). Cached 10 minutes.

    Args:
        network (SolGetValidatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaValidatorsDto
    """

    return sync_detailed(
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetValidatorsNetwork | Unset = UNSET,
) -> Response[SolanaValidatorsDto]:
    """List validators

     Voting validators, and delinquent ones that still hold stake, most stake first: vote account,
    identity, commission, active stake, last epoch's vote credits, and the name, website and icon the
    validator published (self-declared third-party text; https links only). Cached 10 minutes.

    Args:
        network (SolGetValidatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaValidatorsDto]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: SolGetValidatorsNetwork | Unset = UNSET,
) -> SolanaValidatorsDto | None:
    """List validators

     Voting validators, and delinquent ones that still hold stake, most stake first: vote account,
    identity, commission, active stake, last epoch's vote credits, and the name, website and icon the
    validator published (self-declared third-party text; https links only). Cached 10 minutes.

    Args:
        network (SolGetValidatorsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaValidatorsDto
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
        )
    ).parsed
