from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.credential_balance_dto import CredentialBalanceDto
from ...models.error_response import ErrorResponse
from ...models.get_credential_balance_network import GetCredentialBalanceNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    credential: str,
    *,
    network: GetCredentialBalanceNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/addresses/cred/{credential}/balance".format(
            credential=quote(str(credential), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CredentialBalanceDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CredentialBalanceDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CredentialBalanceDto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetCredentialBalanceNetwork | Unset = UNSET,
) -> Response[CredentialBalanceDto | ErrorResponse]:
    """Get the balance of a payment credential

     Everything the payment credential currently holds, summed across every address under it: total
    lovelace plus one entry per native asset. Summed inside Postgres over the same unspent set the
    /cred/{credential}/utxos endpoint pages through, so no UTxO row crosses the wire. A credential that
    holds nothing returns a zero balance rather than a 404. Served by YACI direct SQL with no provider
    fallback.

    Args:
        credential (str):
        network (GetCredentialBalanceNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CredentialBalanceDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        credential=credential,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetCredentialBalanceNetwork | Unset = UNSET,
) -> CredentialBalanceDto | ErrorResponse | None:
    """Get the balance of a payment credential

     Everything the payment credential currently holds, summed across every address under it: total
    lovelace plus one entry per native asset. Summed inside Postgres over the same unspent set the
    /cred/{credential}/utxos endpoint pages through, so no UTxO row crosses the wire. A credential that
    holds nothing returns a zero balance rather than a 404. Served by YACI direct SQL with no provider
    fallback.

    Args:
        credential (str):
        network (GetCredentialBalanceNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CredentialBalanceDto | ErrorResponse
    """

    return sync_detailed(
        credential=credential,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetCredentialBalanceNetwork | Unset = UNSET,
) -> Response[CredentialBalanceDto | ErrorResponse]:
    """Get the balance of a payment credential

     Everything the payment credential currently holds, summed across every address under it: total
    lovelace plus one entry per native asset. Summed inside Postgres over the same unspent set the
    /cred/{credential}/utxos endpoint pages through, so no UTxO row crosses the wire. A credential that
    holds nothing returns a zero balance rather than a 404. Served by YACI direct SQL with no provider
    fallback.

    Args:
        credential (str):
        network (GetCredentialBalanceNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CredentialBalanceDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        credential=credential,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetCredentialBalanceNetwork | Unset = UNSET,
) -> CredentialBalanceDto | ErrorResponse | None:
    """Get the balance of a payment credential

     Everything the payment credential currently holds, summed across every address under it: total
    lovelace plus one entry per native asset. Summed inside Postgres over the same unspent set the
    /cred/{credential}/utxos endpoint pages through, so no UTxO row crosses the wire. A credential that
    holds nothing returns a zero balance rather than a 404. Served by YACI direct SQL with no provider
    fallback.

    Args:
        credential (str):
        network (GetCredentialBalanceNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CredentialBalanceDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            credential=credential,
            client=client,
            network=network,
        )
    ).parsed
