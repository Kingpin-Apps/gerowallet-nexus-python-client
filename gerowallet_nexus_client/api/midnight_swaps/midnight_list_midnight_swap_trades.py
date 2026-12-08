from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trade_list_dto import TradeListDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    *,
    token_a: str | Unset = UNSET,
    token_b: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["tokenA"] = token_a

    params["tokenB"] = token_b

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/swaps/trades".format(
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> TradeListDto | None:
    if response.status_code == 200:
        response_200 = TradeListDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[TradeListDto]:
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
    token_a: str | Unset = UNSET,
    token_b: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[TradeListDto]:
    """List public swap trades

     Swaps of unshielded tokens between two owners in one transaction, newest first, the pair normalized
    so tokenA < tokenB; amounts in base units. Both tokens optional. limit at most 100.

    Args:
        network (str):
        token_a (str | Unset):
        token_b (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradeListDto]
    """

    kwargs = _get_kwargs(
        network=network,
        token_a=token_a,
        token_b=token_b,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    token_a: str | Unset = UNSET,
    token_b: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> TradeListDto | None:
    """List public swap trades

     Swaps of unshielded tokens between two owners in one transaction, newest first, the pair normalized
    so tokenA < tokenB; amounts in base units. Both tokens optional. limit at most 100.

    Args:
        network (str):
        token_a (str | Unset):
        token_b (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradeListDto
    """

    return sync_detailed(
        network=network,
        client=client,
        token_a=token_a,
        token_b=token_b,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    token_a: str | Unset = UNSET,
    token_b: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[TradeListDto]:
    """List public swap trades

     Swaps of unshielded tokens between two owners in one transaction, newest first, the pair normalized
    so tokenA < tokenB; amounts in base units. Both tokens optional. limit at most 100.

    Args:
        network (str):
        token_a (str | Unset):
        token_b (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradeListDto]
    """

    kwargs = _get_kwargs(
        network=network,
        token_a=token_a,
        token_b=token_b,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    token_a: str | Unset = UNSET,
    token_b: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> TradeListDto | None:
    """List public swap trades

     Swaps of unshielded tokens between two owners in one transaction, newest first, the pair normalized
    so tokenA < tokenB; amounts in base units. Both tokens optional. limit at most 100.

    Args:
        network (str):
        token_a (str | Unset):
        token_b (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradeListDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            token_a=token_a,
            token_b=token_b,
            limit=limit,
        )
    ).parsed
