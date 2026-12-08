from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account import Account
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    address: str,
    *,
    block: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["block"] = block

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/evm/{network}/accounts/{address}".format(
            network=quote(str(network), safe=""),
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Account | None:
    if response.status_code == 200:
        response_200 = Account.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Account]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    block: str | Unset = UNSET,
) -> Response[Account]:
    """Native balance and nonce

     Balance and nonce anchored to one block. block = latest (default), pending (mempool-aware nonce) or
    a decimal block number.

    Args:
        network (str):
        address (str):
        block (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        block=block,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    block: str | Unset = UNSET,
) -> Account | None:
    """Native balance and nonce

     Balance and nonce anchored to one block. block = latest (default), pending (mempool-aware nonce) or
    a decimal block number.

    Args:
        network (str):
        address (str):
        block (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account
    """

    return sync_detailed(
        network=network,
        address=address,
        client=client,
        block=block,
    ).parsed


async def asyncio_detailed(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    block: str | Unset = UNSET,
) -> Response[Account]:
    """Native balance and nonce

     Balance and nonce anchored to one block. block = latest (default), pending (mempool-aware nonce) or
    a decimal block number.

    Args:
        network (str):
        address (str):
        block (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        block=block,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    block: str | Unset = UNSET,
) -> Account | None:
    """Native balance and nonce

     Balance and nonce anchored to one block. block = latest (default), pending (mempool-aware nonce) or
    a decimal block number.

    Args:
        network (str):
        address (str):
        block (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account
    """

    return (
        await asyncio_detailed(
            network=network,
            address=address,
            client=client,
            block=block,
        )
    ).parsed
