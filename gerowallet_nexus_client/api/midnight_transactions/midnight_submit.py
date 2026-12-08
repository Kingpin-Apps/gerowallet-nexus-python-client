from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.submit_unshielded_tx_request import SubmitUnshieldedTxRequest
from ...models.submit_unshielded_tx_response import SubmitUnshieldedTxResponse
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: SubmitUnshieldedTxRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/tx/submit".format(
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> SubmitUnshieldedTxResponse | None:
    if response.status_code == 200:
        response_200 = SubmitUnshieldedTxResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SubmitUnshieldedTxResponse]:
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
    body: SubmitUnshieldedTxRequest,
) -> Response[SubmitUnshieldedTxResponse]:
    """Submit a signed transaction

     Submits a signed Midnight transaction. The body is the unproven tx hex plus per-segment signatures
    (hex-packed envelope); the sidecar finalizes, proves, and submits to substrate. Phase 1: returns
    immediately with status='Submitted' (InBlock/Finalized lands later). The unproven tx carries its
    proof witnesses, including the secret of the DUST spend that pays its fee; prove it yourself and use
    /tx/submit-proven to keep them on your machine. Proving is rate-limited per client IP and per device
    (429 MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry
    Retry-After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. Signed bytes built for another ledger or network return 400 with errorCode
    LEDGER_MISMATCH, network and expectedLedger, before anything is proved or submitted: rebuild the
    transaction. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitUnshieldedTxResponse]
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
    body: SubmitUnshieldedTxRequest,
) -> SubmitUnshieldedTxResponse | None:
    """Submit a signed transaction

     Submits a signed Midnight transaction. The body is the unproven tx hex plus per-segment signatures
    (hex-packed envelope); the sidecar finalizes, proves, and submits to substrate. Phase 1: returns
    immediately with status='Submitted' (InBlock/Finalized lands later). The unproven tx carries its
    proof witnesses, including the secret of the DUST spend that pays its fee; prove it yourself and use
    /tx/submit-proven to keep them on your machine. Proving is rate-limited per client IP and per device
    (429 MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry
    Retry-After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. Signed bytes built for another ledger or network return 400 with errorCode
    LEDGER_MISMATCH, network and expectedLedger, before anything is proved or submitted: rebuild the
    transaction. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitUnshieldedTxResponse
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
    body: SubmitUnshieldedTxRequest,
) -> Response[SubmitUnshieldedTxResponse]:
    """Submit a signed transaction

     Submits a signed Midnight transaction. The body is the unproven tx hex plus per-segment signatures
    (hex-packed envelope); the sidecar finalizes, proves, and submits to substrate. Phase 1: returns
    immediately with status='Submitted' (InBlock/Finalized lands later). The unproven tx carries its
    proof witnesses, including the secret of the DUST spend that pays its fee; prove it yourself and use
    /tx/submit-proven to keep them on your machine. Proving is rate-limited per client IP and per device
    (429 MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry
    Retry-After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. Signed bytes built for another ledger or network return 400 with errorCode
    LEDGER_MISMATCH, network and expectedLedger, before anything is proved or submitted: rebuild the
    transaction. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitUnshieldedTxResponse]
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
    body: SubmitUnshieldedTxRequest,
) -> SubmitUnshieldedTxResponse | None:
    """Submit a signed transaction

     Submits a signed Midnight transaction. The body is the unproven tx hex plus per-segment signatures
    (hex-packed envelope); the sidecar finalizes, proves, and submits to substrate. Phase 1: returns
    immediately with status='Submitted' (InBlock/Finalized lands later). The unproven tx carries its
    proof witnesses, including the secret of the DUST spend that pays its fee; prove it yourself and use
    /tx/submit-proven to keep them on your machine. Proving is rate-limited per client IP and per device
    (429 MIDNIGHT_PROVING_RATE_LIMITED) and capped per server (503 MIDNIGHT_PROVER_BUSY); both carry
    Retry-After. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted. Signed bytes built for another ledger or network return 400 with errorCode
    LEDGER_MISMATCH, network and expectedLedger, before anything is proved or submitted: rebuild the
    transaction. A transaction the Midnight node refuses as invalid returns 422 with errorCode
    MIDNIGHT_TX_REJECTED, network and reason (the node's message, e.g. "1010: Invalid Transaction:
    Custom error: 175"). Sending the same transaction again will not help; if an earlier attempt to send
    it ended in an error or timed out, check whether that attempt landed before building and signing a
    new one.

    Args:
        network (str):
        body (SubmitUnshieldedTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitUnshieldedTxResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
