from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_dust_registration_tx_request import BuildDustRegistrationTxRequest
from ...models.build_dust_registration_tx_response import BuildDustRegistrationTxResponse
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: BuildDustRegistrationTxRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/dust/build-registration-tx".format(
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildDustRegistrationTxResponse | None:
    if response.status_code == 200:
        response_200 = BuildDustRegistrationTxResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildDustRegistrationTxResponse]:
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
    body: BuildDustRegistrationTxRequest,
) -> Response[BuildDustRegistrationTxResponse]:
    """Build the DUST registration tx (Cardano)

     Builds the unsigned DUST registration Cardano tx (status='complete'). The datum's c_wallet is the
    address's STAKE key hash (the credential the Midnight indexer keys registrations on, matching the
    portal). Returns tx_cbor ready for the wallet to vkey-sign with BOTH payment and stake keys and
    submit via the standard Cardano submit flow, plus the primitives (validator address, datum,
    redeemer, mint spec) for verification.

    Args:
        network (str):
        body (BuildDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildDustRegistrationTxResponse]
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
    body: BuildDustRegistrationTxRequest,
) -> BuildDustRegistrationTxResponse | None:
    """Build the DUST registration tx (Cardano)

     Builds the unsigned DUST registration Cardano tx (status='complete'). The datum's c_wallet is the
    address's STAKE key hash (the credential the Midnight indexer keys registrations on, matching the
    portal). Returns tx_cbor ready for the wallet to vkey-sign with BOTH payment and stake keys and
    submit via the standard Cardano submit flow, plus the primitives (validator address, datum,
    redeemer, mint spec) for verification.

    Args:
        network (str):
        body (BuildDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildDustRegistrationTxResponse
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
    body: BuildDustRegistrationTxRequest,
) -> Response[BuildDustRegistrationTxResponse]:
    """Build the DUST registration tx (Cardano)

     Builds the unsigned DUST registration Cardano tx (status='complete'). The datum's c_wallet is the
    address's STAKE key hash (the credential the Midnight indexer keys registrations on, matching the
    portal). Returns tx_cbor ready for the wallet to vkey-sign with BOTH payment and stake keys and
    submit via the standard Cardano submit flow, plus the primitives (validator address, datum,
    redeemer, mint spec) for verification.

    Args:
        network (str):
        body (BuildDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildDustRegistrationTxResponse]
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
    body: BuildDustRegistrationTxRequest,
) -> BuildDustRegistrationTxResponse | None:
    """Build the DUST registration tx (Cardano)

     Builds the unsigned DUST registration Cardano tx (status='complete'). The datum's c_wallet is the
    address's STAKE key hash (the credential the Midnight indexer keys registrations on, matching the
    portal). Returns tx_cbor ready for the wallet to vkey-sign with BOTH payment and stake keys and
    submit via the standard Cardano submit flow, plus the primitives (validator address, datum,
    redeemer, mint spec) for verification.

    Args:
        network (str):
        body (BuildDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildDustRegistrationTxResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
