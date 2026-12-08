from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.era_summary_dto import EraSummaryDto
from ...models.error_response import ErrorResponse
from ...models.get_era_summaries_network import GetEraSummariesNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetEraSummariesNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/network/era-summaries",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[EraSummaryDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = EraSummaryDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[EraSummaryDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetEraSummariesNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[EraSummaryDto]]:
    """Get Cardano era summaries for slot-to-time math

     Returns the chain's hard-fork history, oldest era first: era number and name, the slot and epoch it
    began at, the slot and epoch lengths that apply inside it, and the first block of the era. Byron is
    synthesized from the Shelley boundary (it is where the chain starts, so it has no recorded fork
    block) and therefore carries no startBlock or startBlockHash.

    Args:
        network (GetEraSummariesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[EraSummaryDto]]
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
    network: GetEraSummariesNetwork | Unset = UNSET,
) -> ErrorResponse | list[EraSummaryDto] | None:
    """Get Cardano era summaries for slot-to-time math

     Returns the chain's hard-fork history, oldest era first: era number and name, the slot and epoch it
    began at, the slot and epoch lengths that apply inside it, and the first block of the era. Byron is
    synthesized from the Shelley boundary (it is where the chain starts, so it has no recorded fork
    block) and therefore carries no startBlock or startBlockHash.

    Args:
        network (GetEraSummariesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[EraSummaryDto]
    """

    return sync_detailed(
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetEraSummariesNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[EraSummaryDto]]:
    """Get Cardano era summaries for slot-to-time math

     Returns the chain's hard-fork history, oldest era first: era number and name, the slot and epoch it
    began at, the slot and epoch lengths that apply inside it, and the first block of the era. Byron is
    synthesized from the Shelley boundary (it is where the chain starts, so it has no recorded fork
    block) and therefore carries no startBlock or startBlockHash.

    Args:
        network (GetEraSummariesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[EraSummaryDto]]
    """

    kwargs = _get_kwargs(
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetEraSummariesNetwork | Unset = UNSET,
) -> ErrorResponse | list[EraSummaryDto] | None:
    """Get Cardano era summaries for slot-to-time math

     Returns the chain's hard-fork history, oldest era first: era number and name, the slot and epoch it
    began at, the slot and epoch lengths that apply inside it, and the first block of the era. Byron is
    synthesized from the Shelley boundary (it is where the chain starts, so it has no recorded fork
    block) and therefore carries no startBlock or startBlockHash.

    Args:
        network (GetEraSummariesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[EraSummaryDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
        )
    ).parsed
