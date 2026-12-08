from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.calculate_max_ada_network import CalculateMaxAdaNetwork
from ...models.error_response import ErrorResponse
from ...models.max_ada_request import MaxAdaRequest
from ...models.max_ada_response import MaxAdaResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: MaxAdaRequest,
    network: CalculateMaxAdaNetwork | Unset = UNSET,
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
        "url": "/api/tx/max-ada",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | MaxAdaResponse | None:
    if response.status_code == 200:
        response_200 = MaxAdaResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | MaxAdaResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MaxAdaRequest,
    network: CalculateMaxAdaNetwork | Unset = UNSET,
) -> Response[ErrorResponse | MaxAdaResponse]:
    """Calculate the maximum ADA an address can send

     Computes the maximum ADA that can be sent to a destination address by selecting all available UTxOs,
    estimating the transaction fee, and accounting for a change output min-UTxO when native tokens are
    present. Returns max_lovelace = total_balance - estimated_fee - change_min_utxo. Either provide
    UTXOs directly or a sender address to fetch UTXOs from the network.

    Args:
        network (CalculateMaxAdaNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (MaxAdaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MaxAdaResponse]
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
    body: MaxAdaRequest,
    network: CalculateMaxAdaNetwork | Unset = UNSET,
) -> ErrorResponse | MaxAdaResponse | None:
    """Calculate the maximum ADA an address can send

     Computes the maximum ADA that can be sent to a destination address by selecting all available UTxOs,
    estimating the transaction fee, and accounting for a change output min-UTxO when native tokens are
    present. Returns max_lovelace = total_balance - estimated_fee - change_min_utxo. Either provide
    UTXOs directly or a sender address to fetch UTXOs from the network.

    Args:
        network (CalculateMaxAdaNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (MaxAdaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MaxAdaResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MaxAdaRequest,
    network: CalculateMaxAdaNetwork | Unset = UNSET,
) -> Response[ErrorResponse | MaxAdaResponse]:
    """Calculate the maximum ADA an address can send

     Computes the maximum ADA that can be sent to a destination address by selecting all available UTxOs,
    estimating the transaction fee, and accounting for a change output min-UTxO when native tokens are
    present. Returns max_lovelace = total_balance - estimated_fee - change_min_utxo. Either provide
    UTXOs directly or a sender address to fetch UTXOs from the network.

    Args:
        network (CalculateMaxAdaNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (MaxAdaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MaxAdaResponse]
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
    body: MaxAdaRequest,
    network: CalculateMaxAdaNetwork | Unset = UNSET,
) -> ErrorResponse | MaxAdaResponse | None:
    """Calculate the maximum ADA an address can send

     Computes the maximum ADA that can be sent to a destination address by selecting all available UTxOs,
    estimating the transaction fee, and accounting for a change output min-UTxO when native tokens are
    present. Returns max_lovelace = total_balance - estimated_fee - change_min_utxo. Either provide
    UTXOs directly or a sender address to fetch UTXOs from the network.

    Args:
        network (CalculateMaxAdaNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (MaxAdaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MaxAdaResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
