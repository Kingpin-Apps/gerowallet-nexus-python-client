from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.tx_metadata_json_dto import TxMetadataJsonDto
from ...models.tx_metadata_network import TxMetadataNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tx_hash: str,
    *,
    network: TxMetadataNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/transactions/{tx_hash}/metadata".format(
            tx_hash=quote(str(tx_hash), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | TxMetadataJsonDto | None:
    if response.status_code == 200:
        response_200 = TxMetadataJsonDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | TxMetadataJsonDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: TxMetadataNetwork | Unset = UNSET,
) -> Response[ErrorResponse | TxMetadataJsonDto]:
    """Get the metadata of a Cardano transaction as JSON

     Per-label transaction metadata, decoded to JSON (CIP-10 no-schema).

    Args:
        tx_hash (str):
        network (TxMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TxMetadataJsonDto]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: TxMetadataNetwork | Unset = UNSET,
) -> ErrorResponse | TxMetadataJsonDto | None:
    """Get the metadata of a Cardano transaction as JSON

     Per-label transaction metadata, decoded to JSON (CIP-10 no-schema).

    Args:
        tx_hash (str):
        network (TxMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TxMetadataJsonDto
    """

    return sync_detailed(
        tx_hash=tx_hash,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: TxMetadataNetwork | Unset = UNSET,
) -> Response[ErrorResponse | TxMetadataJsonDto]:
    """Get the metadata of a Cardano transaction as JSON

     Per-label transaction metadata, decoded to JSON (CIP-10 no-schema).

    Args:
        tx_hash (str):
        network (TxMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TxMetadataJsonDto]
    """

    kwargs = _get_kwargs(
        tx_hash=tx_hash,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tx_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: TxMetadataNetwork | Unset = UNSET,
) -> ErrorResponse | TxMetadataJsonDto | None:
    """Get the metadata of a Cardano transaction as JSON

     Per-label transaction metadata, decoded to JSON (CIP-10 no-schema).

    Args:
        tx_hash (str):
        network (TxMetadataNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TxMetadataJsonDto
    """

    return (
        await asyncio_detailed(
            tx_hash=tx_hash,
            client=client,
            network=network,
        )
    ).parsed
