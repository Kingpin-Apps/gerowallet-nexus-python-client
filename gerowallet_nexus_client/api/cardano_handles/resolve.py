from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.handle_dto import HandleDto
from ...models.resolve_network import ResolveNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    handle: str,
    *,
    network: ResolveNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/handles/{handle}".format(
            handle=quote(str(handle), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | HandleDto | None:
    if response.status_code == 200:
        response_200 = HandleDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | HandleDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    handle: str,
    *,
    client: AuthenticatedClient | Client,
    network: ResolveNetwork | Unset = UNSET,
) -> Response[ErrorResponse | HandleDto]:
    """Resolve an ADA Handle to an address

     Returns the address currently holding an ADA Handle, with its stake address when it has one. A
    handle is a native token, so this is a live lookup: it follows the token, and changes the moment the
    token is spent to someone else. Accepts the handle with or without its leading dollar sign and in
    any casing. Both the legacy bare-name token and the CIP-68 user token are matched, and the CIP-68
    one wins if both are unspent. Served from cardano-db-sync, so it is available only on networks with
    a chain database configured.

    Args:
        handle (str):
        network (ResolveNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`)
            or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network
            returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | HandleDto]
    """

    kwargs = _get_kwargs(
        handle=handle,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    handle: str,
    *,
    client: AuthenticatedClient | Client,
    network: ResolveNetwork | Unset = UNSET,
) -> ErrorResponse | HandleDto | None:
    """Resolve an ADA Handle to an address

     Returns the address currently holding an ADA Handle, with its stake address when it has one. A
    handle is a native token, so this is a live lookup: it follows the token, and changes the moment the
    token is spent to someone else. Accepts the handle with or without its leading dollar sign and in
    any casing. Both the legacy bare-name token and the CIP-68 user token are matched, and the CIP-68
    one wins if both are unspent. Served from cardano-db-sync, so it is available only on networks with
    a chain database configured.

    Args:
        handle (str):
        network (ResolveNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`)
            or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network
            returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | HandleDto
    """

    return sync_detailed(
        handle=handle,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    handle: str,
    *,
    client: AuthenticatedClient | Client,
    network: ResolveNetwork | Unset = UNSET,
) -> Response[ErrorResponse | HandleDto]:
    """Resolve an ADA Handle to an address

     Returns the address currently holding an ADA Handle, with its stake address when it has one. A
    handle is a native token, so this is a live lookup: it follows the token, and changes the moment the
    token is spent to someone else. Accepts the handle with or without its leading dollar sign and in
    any casing. Both the legacy bare-name token and the CIP-68 user token are matched, and the CIP-68
    one wins if both are unspent. Served from cardano-db-sync, so it is available only on networks with
    a chain database configured.

    Args:
        handle (str):
        network (ResolveNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`)
            or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network
            returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | HandleDto]
    """

    kwargs = _get_kwargs(
        handle=handle,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    handle: str,
    *,
    client: AuthenticatedClient | Client,
    network: ResolveNetwork | Unset = UNSET,
) -> ErrorResponse | HandleDto | None:
    """Resolve an ADA Handle to an address

     Returns the address currently holding an ADA Handle, with its stake address when it has one. A
    handle is a native token, so this is a live lookup: it follows the token, and changes the moment the
    token is spent to someone else. Accepts the handle with or without its leading dollar sign and in
    any casing. Both the legacy bare-name token and the CIP-68 user token are matched, and the CIP-68
    one wins if both are unspent. Served from cardano-db-sync, so it is available only on networks with
    a chain database configured.

    Args:
        handle (str):
        network (ResolveNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`)
            or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network
            returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | HandleDto
    """

    return (
        await asyncio_detailed(
            handle=handle,
            client=client,
            network=network,
        )
    ).parsed
