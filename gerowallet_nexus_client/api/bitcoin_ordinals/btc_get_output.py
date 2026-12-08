from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.btc_get_output_network import BtcGetOutputNetwork
from ...models.output_dto import OutputDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    outpoint: str,
    *,
    network: BtcGetOutputNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/btc/ordinals/outputs/{outpoint}".format(
            outpoint=quote(str(outpoint), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> OutputDto | None:
    if response.status_code == 200:
        response_200 = OutputDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[OutputDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    outpoint: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetOutputNetwork | Unset = UNSET,
) -> Response[OutputDto]:
    """Get inscription IDs + rune balances carried by a UTxO outpoint

    Args:
        outpoint (str):
        network (BtcGetOutputNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OutputDto]
    """

    kwargs = _get_kwargs(
        outpoint=outpoint,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    outpoint: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetOutputNetwork | Unset = UNSET,
) -> OutputDto | None:
    """Get inscription IDs + rune balances carried by a UTxO outpoint

    Args:
        outpoint (str):
        network (BtcGetOutputNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OutputDto
    """

    return sync_detailed(
        outpoint=outpoint,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    outpoint: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetOutputNetwork | Unset = UNSET,
) -> Response[OutputDto]:
    """Get inscription IDs + rune balances carried by a UTxO outpoint

    Args:
        outpoint (str):
        network (BtcGetOutputNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OutputDto]
    """

    kwargs = _get_kwargs(
        outpoint=outpoint,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    outpoint: str,
    *,
    client: AuthenticatedClient | Client,
    network: BtcGetOutputNetwork | Unset = UNSET,
) -> OutputDto | None:
    """Get inscription IDs + rune balances carried by a UTxO outpoint

    Args:
        outpoint (str):
        network (BtcGetOutputNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OutputDto
    """

    return (
        await asyncio_detailed(
            outpoint=outpoint,
            client=client,
            network=network,
        )
    ).parsed
