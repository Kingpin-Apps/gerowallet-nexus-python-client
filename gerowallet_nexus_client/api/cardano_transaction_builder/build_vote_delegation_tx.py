from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_tx_response import BuildTxResponse
from ...models.build_vote_delegation_tx_network import BuildVoteDelegationTxNetwork
from ...models.build_vote_delegation_tx_request import BuildVoteDelegationTxRequest
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BuildVoteDelegationTxRequest,
    network: BuildVoteDelegationTxNetwork | Unset = UNSET,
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
        "url": "/api/tx/build/vote-delegation",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildTxResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BuildTxResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildTxResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BuildVoteDelegationTxRequest,
    network: BuildVoteDelegationTxNetwork | Unset = UNSET,
) -> Response[BuildTxResponse | ErrorResponse]:
    """Build an unsigned vote delegation transaction

     Build an unsigned transaction for delegating voting power to a DRep (Conway era). Supports vote-only
    delegation, combined pool+vote delegation, and registration+delegation combos. Special DRep values:
    'drep_always_abstain' and 'drep_always_no_confidence'. Optionally includes CIP-0149 voluntary DRep
    compensation metadata.

    Args:
        network (BuildVoteDelegationTxNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BuildVoteDelegationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildTxResponse | ErrorResponse]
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
    body: BuildVoteDelegationTxRequest,
    network: BuildVoteDelegationTxNetwork | Unset = UNSET,
) -> BuildTxResponse | ErrorResponse | None:
    """Build an unsigned vote delegation transaction

     Build an unsigned transaction for delegating voting power to a DRep (Conway era). Supports vote-only
    delegation, combined pool+vote delegation, and registration+delegation combos. Special DRep values:
    'drep_always_abstain' and 'drep_always_no_confidence'. Optionally includes CIP-0149 voluntary DRep
    compensation metadata.

    Args:
        network (BuildVoteDelegationTxNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BuildVoteDelegationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildTxResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BuildVoteDelegationTxRequest,
    network: BuildVoteDelegationTxNetwork | Unset = UNSET,
) -> Response[BuildTxResponse | ErrorResponse]:
    """Build an unsigned vote delegation transaction

     Build an unsigned transaction for delegating voting power to a DRep (Conway era). Supports vote-only
    delegation, combined pool+vote delegation, and registration+delegation combos. Special DRep values:
    'drep_always_abstain' and 'drep_always_no_confidence'. Optionally includes CIP-0149 voluntary DRep
    compensation metadata.

    Args:
        network (BuildVoteDelegationTxNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BuildVoteDelegationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildTxResponse | ErrorResponse]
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
    body: BuildVoteDelegationTxRequest,
    network: BuildVoteDelegationTxNetwork | Unset = UNSET,
) -> BuildTxResponse | ErrorResponse | None:
    """Build an unsigned vote delegation transaction

     Build an unsigned transaction for delegating voting power to a DRep (Conway era). Supports vote-only
    delegation, combined pool+vote delegation, and registration+delegation combos. Special DRep values:
    'drep_always_abstain' and 'drep_always_no_confidence'. Optionally includes CIP-0149 voluntary DRep
    compensation metadata.

    Args:
        network (BuildVoteDelegationTxNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BuildVoteDelegationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildTxResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
