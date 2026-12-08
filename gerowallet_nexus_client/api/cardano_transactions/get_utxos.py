from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_utxos_network import GetUtxosNetwork
from ...models.utxo_dto import UtxoDto
from ...models.utxo_request_item import UtxoRequestItem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: list[UtxoRequestItem],
    network: GetUtxosNetwork | Unset = UNSET,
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
        "url": "/api/transactions/utxos",
        "params": params,
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[UtxoDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = UtxoDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[UtxoDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: list[UtxoRequestItem],
    network: GetUtxosNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[UtxoDto]]:
    """Resolve UTxOs by transaction hash and output index

     Retrieve specific UTXOs by their transaction hash and output index. Accepts a list of 1-100 UTXO
    references (txHash + outputIndex) and returns the corresponding UTXO details including address,
    value, assets, and datum information. Each row says whether the output is spent (`spent`,
    `consumed_by_tx`) and, when the indexer can name it, the block that was checked against
    (`checked_at_slot`, `checked_at_block`, `checked_at_block_hash`): the answer holds as of at least
    that block. A reference missing from the response was not found as of the indexer's tip; it may have
    been created in a newer block, so a missing reference is not proof that the output does not exist.

    Args:
        network (GetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (list[UtxoRequestItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[UtxoDto]]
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
    body: list[UtxoRequestItem],
    network: GetUtxosNetwork | Unset = UNSET,
) -> ErrorResponse | list[UtxoDto] | None:
    """Resolve UTxOs by transaction hash and output index

     Retrieve specific UTXOs by their transaction hash and output index. Accepts a list of 1-100 UTXO
    references (txHash + outputIndex) and returns the corresponding UTXO details including address,
    value, assets, and datum information. Each row says whether the output is spent (`spent`,
    `consumed_by_tx`) and, when the indexer can name it, the block that was checked against
    (`checked_at_slot`, `checked_at_block`, `checked_at_block_hash`): the answer holds as of at least
    that block. A reference missing from the response was not found as of the indexer's tip; it may have
    been created in a newer block, so a missing reference is not proof that the output does not exist.

    Args:
        network (GetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (list[UtxoRequestItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[UtxoDto]
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: list[UtxoRequestItem],
    network: GetUtxosNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[UtxoDto]]:
    """Resolve UTxOs by transaction hash and output index

     Retrieve specific UTXOs by their transaction hash and output index. Accepts a list of 1-100 UTXO
    references (txHash + outputIndex) and returns the corresponding UTXO details including address,
    value, assets, and datum information. Each row says whether the output is spent (`spent`,
    `consumed_by_tx`) and, when the indexer can name it, the block that was checked against
    (`checked_at_slot`, `checked_at_block`, `checked_at_block_hash`): the answer holds as of at least
    that block. A reference missing from the response was not found as of the indexer's tip; it may have
    been created in a newer block, so a missing reference is not proof that the output does not exist.

    Args:
        network (GetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (list[UtxoRequestItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[UtxoDto]]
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
    body: list[UtxoRequestItem],
    network: GetUtxosNetwork | Unset = UNSET,
) -> ErrorResponse | list[UtxoDto] | None:
    """Resolve UTxOs by transaction hash and output index

     Retrieve specific UTXOs by their transaction hash and output index. Accepts a list of 1-100 UTXO
    references (txHash + outputIndex) and returns the corresponding UTXO details including address,
    value, assets, and datum information. Each row says whether the output is spent (`spent`,
    `consumed_by_tx`) and, when the indexer can name it, the block that was checked against
    (`checked_at_slot`, `checked_at_block`, `checked_at_block_hash`): the answer holds as of at least
    that block. A reference missing from the response was not found as of the indexer's tip; it may have
    been created in a newer block, so a missing reference is not proof that the output does not exist.

    Args:
        network (GetUtxosNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (list[UtxoRequestItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[UtxoDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
