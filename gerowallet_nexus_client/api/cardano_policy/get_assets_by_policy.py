from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_assets_by_policy_network import GetAssetsByPolicyNetwork
from ...models.policy_asset_dto import PolicyAssetDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    policy_id: str,
    *,
    network: GetAssetsByPolicyNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["page"] = page

    params["pageSize"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/policy/{policy_id}/assets".format(
            policy_id=quote(str(policy_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[PolicyAssetDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = PolicyAssetDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[PolicyAssetDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetsByPolicyNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[PolicyAssetDto]]:
    """List all assets under a Cardano policy ID

     All assets minted under the policy id, with net quantity (mint minus burn). YACI-only.

    Args:
        policy_id (str):
        network (GetAssetsByPolicyNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[PolicyAssetDto]]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        network=network,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetsByPolicyNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[PolicyAssetDto] | None:
    """List all assets under a Cardano policy ID

     All assets minted under the policy id, with net quantity (mint minus burn). YACI-only.

    Args:
        policy_id (str):
        network (GetAssetsByPolicyNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[PolicyAssetDto]
    """

    return sync_detailed(
        policy_id=policy_id,
        client=client,
        network=network,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetsByPolicyNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[PolicyAssetDto]]:
    """List all assets under a Cardano policy ID

     All assets minted under the policy id, with net quantity (mint minus burn). YACI-only.

    Args:
        policy_id (str):
        network (GetAssetsByPolicyNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[PolicyAssetDto]]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        network=network,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAssetsByPolicyNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[PolicyAssetDto] | None:
    """List all assets under a Cardano policy ID

     All assets minted under the policy id, with net quantity (mint minus burn). YACI-only.

    Args:
        policy_id (str):
        network (GetAssetsByPolicyNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[PolicyAssetDto]
    """

    return (
        await asyncio_detailed(
            policy_id=policy_id,
            client=client,
            network=network,
            page=page,
            page_size=page_size,
        )
    ).parsed
