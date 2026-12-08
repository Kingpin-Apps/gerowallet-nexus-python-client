from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sol_submit_network import SolSubmitNetwork
from ...models.solana_tx_submit_request import SolanaTxSubmitRequest
from ...models.solana_tx_submit_response import SolanaTxSubmitResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SolanaTxSubmitRequest,
    network: SolSubmitNetwork | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/sol/txs/submit",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> SolanaTxSubmitResponse | None:
    if response.status_code == 200:
        response_200 = SolanaTxSubmitResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[SolanaTxSubmitResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaTxSubmitRequest,
    network: SolSubmitNetwork | Unset = UNSET,
) -> Response[SolanaTxSubmitResponse]:
    """Submit transaction

     Broadcasts a fully signed transaction (base64 wire format) with preflight simulation at commitment
    `confirmed`. A failed simulation answers 400 with the reason.

    Args:
        network (SolSubmitNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSubmitRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaTxSubmitResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaTxSubmitRequest,
    network: SolSubmitNetwork | Unset = UNSET,
) -> SolanaTxSubmitResponse | None:
    """Submit transaction

     Broadcasts a fully signed transaction (base64 wire format) with preflight simulation at commitment
    `confirmed`. A failed simulation answers 400 with the reason.

    Args:
        network (SolSubmitNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSubmitRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaTxSubmitResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaTxSubmitRequest,
    network: SolSubmitNetwork | Unset = UNSET,
) -> Response[SolanaTxSubmitResponse]:
    """Submit transaction

     Broadcasts a fully signed transaction (base64 wire format) with preflight simulation at commitment
    `confirmed`. A failed simulation answers 400 with the reason.

    Args:
        network (SolSubmitNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSubmitRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SolanaTxSubmitResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SolanaTxSubmitRequest,
    network: SolSubmitNetwork | Unset = UNSET,
) -> SolanaTxSubmitResponse | None:
    """Submit transaction

     Broadcasts a fully signed transaction (base64 wire format) with preflight simulation at commitment
    `confirmed`. A failed simulation answers 400 with the reason.

    Args:
        network (SolSubmitNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (SolanaTxSubmitRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SolanaTxSubmitResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
