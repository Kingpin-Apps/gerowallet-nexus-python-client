from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_policy_transactions_network import GetPolicyTransactionsNetwork
from ...models.policy_transaction_page_dto import PolicyTransactionPageDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    policy_id: str,
    *,
    network: GetPolicyTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/policy/{policy_id}/transactions".format(
            policy_id=quote(str(policy_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | PolicyTransactionPageDto | None:
    if response.status_code == 200:
        response_200 = PolicyTransactionPageDto.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | PolicyTransactionPageDto]:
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
    network: GetPolicyTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[ErrorResponse | PolicyTransactionPageDto]:
    """List transactions involving a policy

     Distinct transactions that produced the policy's currently-unspent outputs, newest first. This is
    narrower than every transaction that ever touched the policy: a transaction whose policy outputs
    have all since been spent does not appear, and neither does the spend side of any transaction,
    because this reads where the tokens ARE rather than every hop they took. Use
    /policy/{policyId}/mints for supply events. Keyset-paged behind an opaque cursor. Cost scales with
    the policy's whole unspent set, so a policy the size of a top-ten fungible token can exceed the
    query timeout. Served by YACI direct SQL with no provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PolicyTransactionPageDto]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> ErrorResponse | PolicyTransactionPageDto | None:
    """List transactions involving a policy

     Distinct transactions that produced the policy's currently-unspent outputs, newest first. This is
    narrower than every transaction that ever touched the policy: a transaction whose policy outputs
    have all since been spent does not appear, and neither does the spend side of any transaction,
    because this reads where the tokens ARE rather than every hop they took. Use
    /policy/{policyId}/mints for supply events. Keyset-paged behind an opaque cursor. Cost scales with
    the policy's whole unspent set, so a policy the size of a top-ten fungible token can exceed the
    query timeout. Served by YACI direct SQL with no provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PolicyTransactionPageDto
    """

    return sync_detailed(
        policy_id=policy_id,
        client=client,
        network=network,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[ErrorResponse | PolicyTransactionPageDto]:
    """List transactions involving a policy

     Distinct transactions that produced the policy's currently-unspent outputs, newest first. This is
    narrower than every transaction that ever touched the policy: a transaction whose policy outputs
    have all since been spent does not appear, and neither does the spend side of any transaction,
    because this reads where the tokens ARE rather than every hop they took. Use
    /policy/{policyId}/mints for supply events. Keyset-paged behind an opaque cursor. Cost scales with
    the policy's whole unspent set, so a policy the size of a top-ten fungible token can exceed the
    query timeout. Served by YACI direct SQL with no provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PolicyTransactionPageDto]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        network=network,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetPolicyTransactionsNetwork | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> ErrorResponse | PolicyTransactionPageDto | None:
    """List transactions involving a policy

     Distinct transactions that produced the policy's currently-unspent outputs, newest first. This is
    narrower than every transaction that ever touched the policy: a transaction whose policy outputs
    have all since been spent does not appear, and neither does the spend side of any transaction,
    because this reads where the tokens ARE rather than every hop they took. Use
    /policy/{policyId}/mints for supply events. Keyset-paged behind an opaque cursor. Cost scales with
    the policy's whole unspent set, so a policy the size of a top-ten fungible token can exceed the
    query timeout. Served by YACI direct SQL with no provider fallback.

    Args:
        policy_id (str):
        network (GetPolicyTransactionsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PolicyTransactionPageDto
    """

    return (
        await asyncio_detailed(
            policy_id=policy_id,
            client=client,
            network=network,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
