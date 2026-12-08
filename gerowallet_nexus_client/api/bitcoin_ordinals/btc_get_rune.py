from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.btc_get_rune_network import BtcGetRuneNetwork
from ...models.rune_dto import RuneDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    rune: str,
    *,
    network: BtcGetRuneNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/ordinals/runes/{rune}".format(
            rune=quote(str(rune), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> RuneDto | None:
    if response.status_code == 200:
        response_200 = RuneDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[RuneDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rune: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetRuneNetwork | Unset = UNSET,
) -> Response[RuneDto]:
    """Get rune metadata by ID (block:tx) or spaced rune name

    Args:
        rune (str):
        network (BtcGetRuneNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RuneDto]
    """

    kwargs = _get_kwargs(
        rune=rune,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    rune: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetRuneNetwork | Unset = UNSET,
) -> RuneDto | None:
    """Get rune metadata by ID (block:tx) or spaced rune name

    Args:
        rune (str):
        network (BtcGetRuneNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RuneDto
    """

    return sync_detailed(
        rune=rune,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    rune: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetRuneNetwork | Unset = UNSET,
) -> Response[RuneDto]:
    """Get rune metadata by ID (block:tx) or spaced rune name

    Args:
        rune (str):
        network (BtcGetRuneNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RuneDto]
    """

    kwargs = _get_kwargs(
        rune=rune,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    rune: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetRuneNetwork | Unset = UNSET,
) -> RuneDto | None:
    """Get rune metadata by ID (block:tx) or spaced rune name

    Args:
        rune (str):
        network (BtcGetRuneNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RuneDto
    """

    return (
        await asyncio_detailed(
            rune=rune,
            client=client,
            network=network,
        )
    ).parsed
