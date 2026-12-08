from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.submit_night_dust_registration_tx_request import SubmitNightDustRegistrationTxRequest
from ...models.submit_night_dust_registration_tx_response import SubmitNightDustRegistrationTxResponse
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: SubmitNightDustRegistrationTxRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/dust/submit-night-registration".format(
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> SubmitNightDustRegistrationTxResponse | None:
    if response.status_code == 200:
        response_200 = SubmitNightDustRegistrationTxResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SubmitNightDustRegistrationTxResponse]:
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
    body: SubmitNightDustRegistrationTxRequest,
) -> Response[SubmitNightDustRegistrationTxResponse]:
    """Submit the DUST registration tx (native)

     Submits the wallet-signed Midnight DUST registration tx. The sidecar splices the NightExternal
    signature, proves the tx and submits it via author_submitExtrinsic. The response carries tx_hash
    (the Substrate extrinsic hash) and ledger_tx_hash (the ledger hash the indexer knows the
    registration by). Proving is rate-limited per client IP and per device (429
    MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry Retry-
    After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitNightDustRegistrationTxResponse]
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
    body: SubmitNightDustRegistrationTxRequest,
) -> SubmitNightDustRegistrationTxResponse | None:
    """Submit the DUST registration tx (native)

     Submits the wallet-signed Midnight DUST registration tx. The sidecar splices the NightExternal
    signature, proves the tx and submits it via author_submitExtrinsic. The response carries tx_hash
    (the Substrate extrinsic hash) and ledger_tx_hash (the ledger hash the indexer knows the
    registration by). Proving is rate-limited per client IP and per device (429
    MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry Retry-
    After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitNightDustRegistrationTxResponse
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
    body: SubmitNightDustRegistrationTxRequest,
) -> Response[SubmitNightDustRegistrationTxResponse]:
    """Submit the DUST registration tx (native)

     Submits the wallet-signed Midnight DUST registration tx. The sidecar splices the NightExternal
    signature, proves the tx and submits it via author_submitExtrinsic. The response carries tx_hash
    (the Substrate extrinsic hash) and ledger_tx_hash (the ledger hash the indexer knows the
    registration by). Proving is rate-limited per client IP and per device (429
    MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry Retry-
    After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitNightDustRegistrationTxResponse]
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
    body: SubmitNightDustRegistrationTxRequest,
) -> SubmitNightDustRegistrationTxResponse | None:
    """Submit the DUST registration tx (native)

     Submits the wallet-signed Midnight DUST registration tx. The sidecar splices the NightExternal
    signature, proves the tx and submits it via author_submitExtrinsic. The response carries tx_hash
    (the Substrate extrinsic hash) and ledger_tx_hash (the ledger hash the indexer knows the
    registration by). Proving is rate-limited per client IP and per device (429
    MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry Retry-
    After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitNightDustRegistrationTxResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
