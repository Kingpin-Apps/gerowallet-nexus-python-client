from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bitcoin_block_dto import BitcoinBlockDto
from ...models.btc_get_block_network import BtcGetBlockNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id_or_height: str,
    *,
    network: BtcGetBlockNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/blocks/{id_or_height}".format(
            id_or_height=quote(str(id_or_height), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BitcoinBlockDto | None:
    if response.status_code == 200:
        response_200 = BitcoinBlockDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BitcoinBlockDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id_or_height: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetBlockNetwork | Unset = UNSET,
) -> Response[BitcoinBlockDto]:
    """Get block by hash or height

    Args:
        id_or_height (str):
        network (BtcGetBlockNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinBlockDto]
    """

    kwargs = _get_kwargs(
        id_or_height=id_or_height,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id_or_height: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetBlockNetwork | Unset = UNSET,
) -> BitcoinBlockDto | None:
    """Get block by hash or height

    Args:
        id_or_height (str):
        network (BtcGetBlockNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinBlockDto
    """

    return sync_detailed(
        id_or_height=id_or_height,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    id_or_height: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetBlockNetwork | Unset = UNSET,
) -> Response[BitcoinBlockDto]:
    """Get block by hash or height

    Args:
        id_or_height (str):
        network (BtcGetBlockNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitcoinBlockDto]
    """

    kwargs = _get_kwargs(
        id_or_height=id_or_height,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id_or_height: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetBlockNetwork | Unset = UNSET,
) -> BitcoinBlockDto | None:
    """Get block by hash or height

    Args:
        id_or_height (str):
        network (BtcGetBlockNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitcoinBlockDto
    """

    return (
        await asyncio_detailed(
            id_or_height=id_or_height,
            client=client,
            network=network,
        )
    ).parsed
