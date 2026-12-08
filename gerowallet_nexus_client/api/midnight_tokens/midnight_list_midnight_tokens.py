from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.token_list_dto import TokenListDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    *,
    q: str | Unset = UNSET,
    verified_only: bool | Unset = False,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["verifiedOnly"] = verified_only

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/tokens".format(
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> TokenListDto | None:
    if response.status_code == 200:
        response_200 = TokenListDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[TokenListDto]:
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
    q: str | Unset = UNSET,
    verified_only: bool | Unset = False,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[TokenListDto]:
    """List known tokens

     Curated tokens and every unshielded token type seen on chain, verified first, then by holders. q
    matches a symbol or name prefix or a token type prefix. Metadata precedence: CURATED, then MIP0018,
    then NONE; only curated entries are verified. limit at most 200.

    Args:
        network (str):
        q (str | Unset):
        verified_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TokenListDto]
    """

    kwargs = _get_kwargs(
        network=network,
        q=q,
        verified_only=verified_only,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    verified_only: bool | Unset = False,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> TokenListDto | None:
    """List known tokens

     Curated tokens and every unshielded token type seen on chain, verified first, then by holders. q
    matches a symbol or name prefix or a token type prefix. Metadata precedence: CURATED, then MIP0018,
    then NONE; only curated entries are verified. limit at most 200.

    Args:
        network (str):
        q (str | Unset):
        verified_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TokenListDto
    """

    return sync_detailed(
        network=network,
        client=client,
        q=q,
        verified_only=verified_only,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    verified_only: bool | Unset = False,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[TokenListDto]:
    """List known tokens

     Curated tokens and every unshielded token type seen on chain, verified first, then by holders. q
    matches a symbol or name prefix or a token type prefix. Metadata precedence: CURATED, then MIP0018,
    then NONE; only curated entries are verified. limit at most 200.

    Args:
        network (str):
        q (str | Unset):
        verified_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TokenListDto]
    """

    kwargs = _get_kwargs(
        network=network,
        q=q,
        verified_only=verified_only,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    verified_only: bool | Unset = False,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> TokenListDto | None:
    """List known tokens

     Curated tokens and every unshielded token type seen on chain, verified first, then by holders. q
    matches a symbol or name prefix or a token type prefix. Metadata precedence: CURATED, then MIP0018,
    then NONE; only curated entries are verified. limit at most 200.

    Args:
        network (str):
        q (str | Unset):
        verified_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TokenListDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            q=q,
            verified_only=verified_only,
            limit=limit,
            offset=offset,
        )
    ).parsed
