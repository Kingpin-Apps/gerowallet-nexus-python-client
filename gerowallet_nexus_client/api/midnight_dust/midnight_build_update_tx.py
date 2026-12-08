from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_dust_manage_tx_request import BuildDustManageTxRequest
from ...models.build_dust_registration_tx_response import BuildDustRegistrationTxResponse
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: BuildDustManageTxRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/dust/build-update-tx".format(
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
    body: BuildDustManageTxRequest,
) -> Response[BuildDustRegistrationTxResponse]:
    """Build the DUST mapping update tx (Cardano)

     Builds the unsigned DUST mapping update Cardano tx: spends the registration UTxO and re-outputs the
    mapping NFT with a new datum pointing at dust_address_hex (script-authorized via a withdrawal from
    the validator's reward account). The wallet vkey-signs with payment + stake keys. Returns 409
    {error: 'mapping_unchanged'} when dust_address_hex already equals the on-chain datum's: rebuilding
    an identical mapping costs the fee for nothing and interrupts DUST generation. cNIGHT handling
    depends on the network: on midnight-mainnet and midnight-preview the update also spends and re-
    creates the wallet's cNIGHT UTxOs in the same tx, so DUST moves to the new destination right away
    and no follow-up transfer is needed. On midnight-preprod, until Nexus's preprod cutover, cNIGHT is
    left out of the tx and DUST for the new destination starts once the wallet moves its NIGHT in a
    later tx (a self-transfer is enough); the response note says so when cNIGHT was left out.

    Args:
        network (str):
        body (BuildDustManageTxRequest):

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
    body: BuildDustManageTxRequest,
) -> BuildDustRegistrationTxResponse | None:
    """Build the DUST mapping update tx (Cardano)

     Builds the unsigned DUST mapping update Cardano tx: spends the registration UTxO and re-outputs the
    mapping NFT with a new datum pointing at dust_address_hex (script-authorized via a withdrawal from
    the validator's reward account). The wallet vkey-signs with payment + stake keys. Returns 409
    {error: 'mapping_unchanged'} when dust_address_hex already equals the on-chain datum's: rebuilding
    an identical mapping costs the fee for nothing and interrupts DUST generation. cNIGHT handling
    depends on the network: on midnight-mainnet and midnight-preview the update also spends and re-
    creates the wallet's cNIGHT UTxOs in the same tx, so DUST moves to the new destination right away
    and no follow-up transfer is needed. On midnight-preprod, until Nexus's preprod cutover, cNIGHT is
    left out of the tx and DUST for the new destination starts once the wallet moves its NIGHT in a
    later tx (a self-transfer is enough); the response note says so when cNIGHT was left out.

    Args:
        network (str):
        body (BuildDustManageTxRequest):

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
    body: BuildDustManageTxRequest,
) -> Response[BuildDustRegistrationTxResponse]:
    """Build the DUST mapping update tx (Cardano)

     Builds the unsigned DUST mapping update Cardano tx: spends the registration UTxO and re-outputs the
    mapping NFT with a new datum pointing at dust_address_hex (script-authorized via a withdrawal from
    the validator's reward account). The wallet vkey-signs with payment + stake keys. Returns 409
    {error: 'mapping_unchanged'} when dust_address_hex already equals the on-chain datum's: rebuilding
    an identical mapping costs the fee for nothing and interrupts DUST generation. cNIGHT handling
    depends on the network: on midnight-mainnet and midnight-preview the update also spends and re-
    creates the wallet's cNIGHT UTxOs in the same tx, so DUST moves to the new destination right away
    and no follow-up transfer is needed. On midnight-preprod, until Nexus's preprod cutover, cNIGHT is
    left out of the tx and DUST for the new destination starts once the wallet moves its NIGHT in a
    later tx (a self-transfer is enough); the response note says so when cNIGHT was left out.

    Args:
        network (str):
        body (BuildDustManageTxRequest):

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
    body: BuildDustManageTxRequest,
) -> BuildDustRegistrationTxResponse | None:
    """Build the DUST mapping update tx (Cardano)

     Builds the unsigned DUST mapping update Cardano tx: spends the registration UTxO and re-outputs the
    mapping NFT with a new datum pointing at dust_address_hex (script-authorized via a withdrawal from
    the validator's reward account). The wallet vkey-signs with payment + stake keys. Returns 409
    {error: 'mapping_unchanged'} when dust_address_hex already equals the on-chain datum's: rebuilding
    an identical mapping costs the fee for nothing and interrupts DUST generation. cNIGHT handling
    depends on the network: on midnight-mainnet and midnight-preview the update also spends and re-
    creates the wallet's cNIGHT UTxOs in the same tx, so DUST moves to the new destination right away
    and no follow-up transfer is needed. On midnight-preprod, until Nexus's preprod cutover, cNIGHT is
    left out of the tx and DUST for the new destination starts once the wallet moves its NIGHT in a
    later tx (a self-transfer is enough); the response note says so when cNIGHT was left out.

    Args:
        network (str):
        body (BuildDustManageTxRequest):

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
