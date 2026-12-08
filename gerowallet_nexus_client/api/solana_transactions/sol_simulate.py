from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_simulate_network import SolSimulateNetwork
from ...models.solana_simulation_dto import SolanaSimulationDto
from ...models.solana_tx_simulate_request import SolanaTxSimulateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SolanaTxSimulateRequest,
    network: SolSimulateNetwork | Unset = UNSET,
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
        "url": "/api/sol/txs/simulate",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> SolanaSimulationDto | None:
    if response.status_code == 200:
        response_200 = SolanaSimulationDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SolanaSimulationDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaTxSimulateRequest,
    network: SolSimulateNetwork | Unset = UNSET,
) -> Response[SolanaSimulationDto]:
    """Simulate transaction

     Runs a transaction (base64 wire format) through RPC `simulateTransaction` without broadcasting it:
    signatures are not verified and the recent blockhash is replaced, so an unsigned transaction
    simulates too. Returns the outcome, program logs, compute units and the requested accounts (at most
    32) as they were just before (`before`, read at its own slot) and as the simulation left them
    (`after`, at the simulation's `slot`), decoded where the node can (jsonParsed). `after` is null when
    the simulation failed; an account the transaction did not load appears in `after` unchanged. A
    wallet compares the two to preview a dApp's transaction. A malformed transaction answers 400.

    Args:
        network (SolSimulateNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSimulateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaSimulationDto]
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
    body: SolanaTxSimulateRequest,
    network: SolSimulateNetwork | Unset = UNSET,
) -> SolanaSimulationDto | None:
    """Simulate transaction

     Runs a transaction (base64 wire format) through RPC `simulateTransaction` without broadcasting it:
    signatures are not verified and the recent blockhash is replaced, so an unsigned transaction
    simulates too. Returns the outcome, program logs, compute units and the requested accounts (at most
    32) as they were just before (`before`, read at its own slot) and as the simulation left them
    (`after`, at the simulation's `slot`), decoded where the node can (jsonParsed). `after` is null when
    the simulation failed; an account the transaction did not load appears in `after` unchanged. A
    wallet compares the two to preview a dApp's transaction. A malformed transaction answers 400.

    Args:
        network (SolSimulateNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSimulateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaSimulationDto
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaTxSimulateRequest,
    network: SolSimulateNetwork | Unset = UNSET,
) -> Response[SolanaSimulationDto]:
    """Simulate transaction

     Runs a transaction (base64 wire format) through RPC `simulateTransaction` without broadcasting it:
    signatures are not verified and the recent blockhash is replaced, so an unsigned transaction
    simulates too. Returns the outcome, program logs, compute units and the requested accounts (at most
    32) as they were just before (`before`, read at its own slot) and as the simulation left them
    (`after`, at the simulation's `slot`), decoded where the node can (jsonParsed). `after` is null when
    the simulation failed; an account the transaction did not load appears in `after` unchanged. A
    wallet compares the two to preview a dApp's transaction. A malformed transaction answers 400.

    Args:
        network (SolSimulateNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSimulateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaSimulationDto]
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
    body: SolanaTxSimulateRequest,
    network: SolSimulateNetwork | Unset = UNSET,
) -> SolanaSimulationDto | None:
    """Simulate transaction

     Runs a transaction (base64 wire format) through RPC `simulateTransaction` without broadcasting it:
    signatures are not verified and the recent blockhash is replaced, so an unsigned transaction
    simulates too. Returns the outcome, program logs, compute units and the requested accounts (at most
    32) as they were just before (`before`, read at its own slot) and as the simulation left them
    (`after`, at the simulation's `slot`), decoded where the node can (jsonParsed). `after` is null when
    the simulation failed; an account the transaction did not load appears in `after` unchanged. A
    wallet compares the two to preview a dApp's transaction. A malformed transaction answers 400.

    Args:
        network (SolSimulateNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSimulateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaSimulationDto
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
