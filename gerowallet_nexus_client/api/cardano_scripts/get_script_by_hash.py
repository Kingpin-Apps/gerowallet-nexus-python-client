from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_script_by_hash_network import GetScriptByHashNetwork
from ...models.script_detail_dto import ScriptDetailDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    script_hash: str,
    *,
    network: GetScriptByHashNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/scripts/{script_hash}".format(
            script_hash=quote(str(script_hash), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | ScriptDetailDto | None:
    if response.status_code == 200:
        response_200 = ScriptDetailDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | ScriptDetailDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetScriptByHashNetwork | Unset = UNSET,
) -> Response[ErrorResponse | ScriptDetailDto]:
    """Get a Cardano script by hash

     Resolve a script by its hash. Returns the canonical type (plutusV1/plutusV2/plutusV3/native) with
    the Plutus CBOR or native-script JSON.

    Args:
        script_hash (str):
        network (GetScriptByHashNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ScriptDetailDto]
    """

    kwargs = _get_kwargs(
        script_hash=script_hash,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetScriptByHashNetwork | Unset = UNSET,
) -> ErrorResponse | ScriptDetailDto | None:
    """Get a Cardano script by hash

     Resolve a script by its hash. Returns the canonical type (plutusV1/plutusV2/plutusV3/native) with
    the Plutus CBOR or native-script JSON.

    Args:
        script_hash (str):
        network (GetScriptByHashNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ScriptDetailDto
    """

    return sync_detailed(
        script_hash=script_hash,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetScriptByHashNetwork | Unset = UNSET,
) -> Response[ErrorResponse | ScriptDetailDto]:
    """Get a Cardano script by hash

     Resolve a script by its hash. Returns the canonical type (plutusV1/plutusV2/plutusV3/native) with
    the Plutus CBOR or native-script JSON.

    Args:
        script_hash (str):
        network (GetScriptByHashNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ScriptDetailDto]
    """

    kwargs = _get_kwargs(
        script_hash=script_hash,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetScriptByHashNetwork | Unset = UNSET,
) -> ErrorResponse | ScriptDetailDto | None:
    """Get a Cardano script by hash

     Resolve a script by its hash. Returns the canonical type (plutusV1/plutusV2/plutusV3/native) with
    the Plutus CBOR or native-script JSON.

    Args:
        script_hash (str):
        network (GetScriptByHashNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ScriptDetailDto
    """

    return (
        await asyncio_detailed(
            script_hash=script_hash,
            client=client,
            network=network,
        )
    ).parsed
