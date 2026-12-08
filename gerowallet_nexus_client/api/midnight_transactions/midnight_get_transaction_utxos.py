from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.midnight_transaction_utxos_dto import MidnightTransactionUtxosDto
from ...types import Response


def _get_kwargs(
    network: str,
    tx_hash: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/transactions/{tx_hash}/utxos".format(
            network=quote(str(network), safe=""),
            tx_hash=quote(str(tx_hash), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MidnightTransactionUtxosDto | None:
    if response.status_code == 200:
        response_200 = MidnightTransactionUtxosDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MidnightTransactionUtxosDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[MidnightTransactionUtxosDto]:
    """Get transaction UTXOs

     The unshielded-UTXO view of a Midnight transaction: created and spent unshielded outputs, with per-
    UTXO DUST-generation status.

    Args:
        network (str):
        tx_hash (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MidnightTransactionUtxosDto]
    """

    kwargs = _get_kwargs(
        network=network,
        tx_hash=tx_hash,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
) -> MidnightTransactionUtxosDto | None:
    """Get transaction UTXOs

     The unshielded-UTXO view of a Midnight transaction: created and spent unshielded outputs, with per-
    UTXO DUST-generation status.

    Args:
        network (str):
        tx_hash (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MidnightTransactionUtxosDto
    """

    return sync_detailed(
        network=network,
        tx_hash=tx_hash,
        client=client,
    ).parsed


async def asyncio_detailed(
    network: str,
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[MidnightTransactionUtxosDto]:
    """Get transaction UTXOs

     The unshielded-UTXO view of a Midnight transaction: created and spent unshielded outputs, with per-
    UTXO DUST-generation status.

    Args:
        network (str):
        tx_hash (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MidnightTransactionUtxosDto]
    """

    kwargs = _get_kwargs(
        network=network,
        tx_hash=tx_hash,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
) -> MidnightTransactionUtxosDto | None:
    """Get transaction UTXOs

     The unshielded-UTXO view of a Midnight transaction: created and spent unshielded outputs, with per-
    UTXO DUST-generation status.

    Args:
        network (str):
        tx_hash (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MidnightTransactionUtxosDto
    """

    return (
        await asyncio_detailed(
            network=network,
            tx_hash=tx_hash,
            client=client,
        )
    ).parsed
