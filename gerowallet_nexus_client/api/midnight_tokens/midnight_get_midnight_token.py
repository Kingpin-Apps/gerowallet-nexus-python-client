from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.token_dto import TokenDto
from ...types import Response


def _get_kwargs(
    network: str,
    token_type: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/tokens/{token_type}".format(
            network=quote(str(network), safe=""),
            token_type=quote(str(token_type), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> TokenDto | None:
    if response.status_code == 200:
        response_200 = TokenDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[TokenDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    token_type: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[TokenDto]:
    """Get one token

     One catalog entry by its 64-hex token type; 404 {"code":"TOKEN_UNKNOWN"} when unknown.

    Args:
        network (str):
        token_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TokenDto]
    """

    kwargs = _get_kwargs(
        network=network,
        token_type=token_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    token_type: str,
    *,
    client: AuthenticatedClient | Client,
) -> TokenDto | None:
    """Get one token

     One catalog entry by its 64-hex token type; 404 {"code":"TOKEN_UNKNOWN"} when unknown.

    Args:
        network (str):
        token_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TokenDto
    """

    return sync_detailed(
        network=network,
        token_type=token_type,
        client=client,
    ).parsed


async def asyncio_detailed(
    network: str,
    token_type: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[TokenDto]:
    """Get one token

     One catalog entry by its 64-hex token type; 404 {"code":"TOKEN_UNKNOWN"} when unknown.

    Args:
        network (str):
        token_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TokenDto]
    """

    kwargs = _get_kwargs(
        network=network,
        token_type=token_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    token_type: str,
    *,
    client: AuthenticatedClient | Client,
) -> TokenDto | None:
    """Get one token

     One catalog entry by its 64-hex token type; 404 {"code":"TOKEN_UNKNOWN"} when unknown.

    Args:
        network (str):
        token_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TokenDto
    """

    return (
        await asyncio_detailed(
            network=network,
            token_type=token_type,
            client=client,
        )
    ).parsed
