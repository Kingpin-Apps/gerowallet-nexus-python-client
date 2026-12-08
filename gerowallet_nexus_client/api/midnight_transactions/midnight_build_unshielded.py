from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_unshielded_tx_request import BuildUnshieldedTxRequest
from ...models.build_unshielded_tx_response import BuildUnshieldedTxResponse
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: BuildUnshieldedTxRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/tx/build-unshielded".format(
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildUnshieldedTxResponse | None:
    if response.status_code == 200:
        response_200 = BuildUnshieldedTxResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildUnshieldedTxResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: BuildUnshieldedTxRequest,
) -> Response[BuildUnshieldedTxResponse]:
    """Build an unshielded transfer

     Builds an unshielded NIGHT transfer transaction (Phase 1: NIGHT-only). Returns the serialized
    unproven tx plus the per-segment hashes the wallet must sign. Set swapMode=true to build the
    UNSHIELDED HALF of a shield (public-to-private) conversion instead: outputs[] must then be empty (a
    shield has no payment output) and swapAmount carries the amount being shielded; only change (if any)
    returns to fromAddress. The wallet merges the result with a shielded-side offer client-side. A
    network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. An address whose UTxOs cannot cover the outputs (or that has none) returns 422 with
    errorCode INSUFFICIENT_FUNDS and network; nothing was built.

    Args:
        network (str):
        body (BuildUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildUnshieldedTxResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: BuildUnshieldedTxRequest,
) -> BuildUnshieldedTxResponse | None:
    """Build an unshielded transfer

     Builds an unshielded NIGHT transfer transaction (Phase 1: NIGHT-only). Returns the serialized
    unproven tx plus the per-segment hashes the wallet must sign. Set swapMode=true to build the
    UNSHIELDED HALF of a shield (public-to-private) conversion instead: outputs[] must then be empty (a
    shield has no payment output) and swapAmount carries the amount being shielded; only change (if any)
    returns to fromAddress. The wallet merges the result with a shielded-side offer client-side. A
    network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. An address whose UTxOs cannot cover the outputs (or that has none) returns 422 with
    errorCode INSUFFICIENT_FUNDS and network; nothing was built.

    Args:
        network (str):
        body (BuildUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildUnshieldedTxResponse
    """

    return sync_detailed(
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: BuildUnshieldedTxRequest,
) -> Response[BuildUnshieldedTxResponse]:
    """Build an unshielded transfer

     Builds an unshielded NIGHT transfer transaction (Phase 1: NIGHT-only). Returns the serialized
    unproven tx plus the per-segment hashes the wallet must sign. Set swapMode=true to build the
    UNSHIELDED HALF of a shield (public-to-private) conversion instead: outputs[] must then be empty (a
    shield has no payment output) and swapAmount carries the amount being shielded; only change (if any)
    returns to fromAddress. The wallet merges the result with a shielded-side offer client-side. A
    network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. An address whose UTxOs cannot cover the outputs (or that has none) returns 422 with
    errorCode INSUFFICIENT_FUNDS and network; nothing was built.

    Args:
        network (str):
        body (BuildUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildUnshieldedTxResponse]
    """

    kwargs = _get_kwargs(
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: BuildUnshieldedTxRequest,
) -> BuildUnshieldedTxResponse | None:
    """Build an unshielded transfer

     Builds an unshielded NIGHT transfer transaction (Phase 1: NIGHT-only). Returns the serialized
    unproven tx plus the per-segment hashes the wallet must sign. Set swapMode=true to build the
    UNSHIELDED HALF of a shield (public-to-private) conversion instead: outputs[] must then be empty (a
    shield has no payment output) and swapAmount carries the amount being shielded; only change (if any)
    returns to fromAddress. The wallet merges the result with a shielded-side offer client-side. A
    network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. An address whose UTxOs cannot cover the outputs (or that has none) returns 422 with
    errorCode INSUFFICIENT_FUNDS and network; nothing was built.

    Args:
        network (str):
        body (BuildUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildUnshieldedTxResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
