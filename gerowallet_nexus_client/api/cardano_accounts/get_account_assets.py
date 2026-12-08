from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_balance_dto import AssetBalanceDto
from ...models.error_response import ErrorResponse
from ...models.get_account_assets_network import GetAccountAssetsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    network: GetAccountAssetsNetwork | Unset = UNSET,
    policy: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["policy"] = policy

    params["page"] = page

    params["pageSize"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/account/{stake_address}/assets".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[AssetBalanceDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AssetBalanceDto.from_dict(response_200_item_data)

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
) -> Response[ErrorResponse | list[AssetBalanceDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAssetsNetwork | Unset = UNSET,
    policy: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[AssetBalanceDto]]:
    """List the native assets held by a stake account

     Aggregated asset balances held under the stake account across all unspent UTxOs, with an optional
    policy filter, largest quantity first and then by unit. Read from cardano-db-sync or YACI direct
    SQL; when neither answers, Koios /account_assets does, ordered by policy id and asset name instead.

    Args:
        stake_address (str):
        network (GetAccountAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        policy (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AssetBalanceDto]]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
        policy=policy,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAssetsNetwork | Unset = UNSET,
    policy: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[AssetBalanceDto] | None:
    """List the native assets held by a stake account

     Aggregated asset balances held under the stake account across all unspent UTxOs, with an optional
    policy filter, largest quantity first and then by unit. Read from cardano-db-sync or YACI direct
    SQL; when neither answers, Koios /account_assets does, ordered by policy id and asset name instead.

    Args:
        stake_address (str):
        network (GetAccountAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        policy (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AssetBalanceDto]
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        network=network,
        policy=policy,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAssetsNetwork | Unset = UNSET,
    policy: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[AssetBalanceDto]]:
    """List the native assets held by a stake account

     Aggregated asset balances held under the stake account across all unspent UTxOs, with an optional
    policy filter, largest quantity first and then by unit. Read from cardano-db-sync or YACI direct
    SQL; when neither answers, Koios /account_assets does, ordered by policy id and asset name instead.

    Args:
        stake_address (str):
        network (GetAccountAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        policy (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[AssetBalanceDto]]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        network=network,
        policy=policy,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetAccountAssetsNetwork | Unset = UNSET,
    policy: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[AssetBalanceDto] | None:
    """List the native assets held by a stake account

     Aggregated asset balances held under the stake account across all unspent UTxOs, with an optional
    policy filter, largest quantity first and then by unit. Read from cardano-db-sync or YACI direct
    SQL; when neither answers, Koios /account_assets does, ordered by policy id and asset name instead.

    Args:
        stake_address (str):
        network (GetAccountAssetsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        policy (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[AssetBalanceDto]
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            network=network,
            policy=policy,
            page=page,
            page_size=page_size,
        )
    ).parsed
