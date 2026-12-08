from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_night_dust_registration_tx_request import BuildNightDustRegistrationTxRequest
from ...models.build_night_dust_registration_tx_response import BuildNightDustRegistrationTxResponse
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: BuildNightDustRegistrationTxRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/dust/build-night-registration".format(
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BuildNightDustRegistrationTxResponse | None:
    if response.status_code == 200:
        response_200 = BuildNightDustRegistrationTxResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BuildNightDustRegistrationTxResponse]:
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
    body: BuildNightDustRegistrationTxRequest,
) -> Response[BuildNightDustRegistrationTxResponse]:
    """Build the DUST registration tx (native)

     Builds the Midnight-native DUST registration tx (Path A). Returns the unproven tx hex plus the
    single NightExternal signature payload for the wallet to sign and submit via /dust/submit-night-
    registration. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted.

    Args:
        network (str):
        body (BuildNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildNightDustRegistrationTxResponse]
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
    body: BuildNightDustRegistrationTxRequest,
) -> BuildNightDustRegistrationTxResponse | None:
    """Build the DUST registration tx (native)

     Builds the Midnight-native DUST registration tx (Path A). Returns the unproven tx hex plus the
    single NightExternal signature payload for the wallet to sign and submit via /dust/submit-night-
    registration. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted.

    Args:
        network (str):
        body (BuildNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildNightDustRegistrationTxResponse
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
    body: BuildNightDustRegistrationTxRequest,
) -> Response[BuildNightDustRegistrationTxResponse]:
    """Build the DUST registration tx (native)

     Builds the Midnight-native DUST registration tx (Path A). Returns the unproven tx hex plus the
    single NightExternal signature payload for the wallet to sign and submit via /dust/submit-night-
    registration. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted.

    Args:
        network (str):
        body (BuildNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuildNightDustRegistrationTxResponse]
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
    body: BuildNightDustRegistrationTxRequest,
) -> BuildNightDustRegistrationTxResponse | None:
    """Build the DUST registration tx (native)

     Builds the Midnight-native DUST registration tx (Path A). Returns the unproven tx hex plus the
    single NightExternal signature payload for the wallet to sign and submit via /dust/submit-night-
    registration. A network whose writes are closed answers 501 MIDNIGHT_NETWORK_UPGRADING with a reason
    (NETWORK_UPGRADING; more reasons may be added) and no Retry-After; nothing was built, proved or
    submitted.

    Args:
        network (str):
        body (BuildNightDustRegistrationTxRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuildNightDustRegistrationTxResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
