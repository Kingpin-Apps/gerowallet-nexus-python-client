from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_referrals_network import GetReferralsNetwork
from ...models.real_fi_referrals import RealFiReferrals
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetReferralsNetwork | Unset = UNSET,
    address: str,
    issue_code: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["address"] = address

    params["issueCode"] = issue_code

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/realfi/referrals",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> RealFiReferrals | None:
    if response.status_code == 200:
        response_200 = RealFiReferrals.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[RealFiReferrals]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetReferralsNetwork | Unset = UNSET,
    address: str,
    issue_code: bool | Unset = False,
) -> Response[RealFiReferrals]:
    """A wallet's referral results, and optionally its code

     issueCode defaults to FALSE and should stay false on a dashboard fan-out. RealFi's referrerCode
    query WRITES: the first read for an address mints a code right then, so asking for one enrols that
    wallet in the referral programme. Send issueCode=true only when the user has actually asked for
    their invite link. invitedCount and rewardPoints are real reads and always populated. There is no
    way to APPLY someone else's code, so a client can show results but cannot close the loop.

    Args:
        network (GetReferralsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):
        issue_code (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiReferrals]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        issue_code=issue_code,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: GetReferralsNetwork | Unset = UNSET,
    address: str,
    issue_code: bool | Unset = False,
) -> RealFiReferrals | None:
    """A wallet's referral results, and optionally its code

     issueCode defaults to FALSE and should stay false on a dashboard fan-out. RealFi's referrerCode
    query WRITES: the first read for an address mints a code right then, so asking for one enrols that
    wallet in the referral programme. Send issueCode=true only when the user has actually asked for
    their invite link. invitedCount and rewardPoints are real reads and always populated. There is no
    way to APPLY someone else's code, so a client can show results but cannot close the loop.

    Args:
        network (GetReferralsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):
        issue_code (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiReferrals
    """

    return sync_detailed(
        client=client,
        network=network,
        address=address,
        issue_code=issue_code,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetReferralsNetwork | Unset = UNSET,
    address: str,
    issue_code: bool | Unset = False,
) -> Response[RealFiReferrals]:
    """A wallet's referral results, and optionally its code

     issueCode defaults to FALSE and should stay false on a dashboard fan-out. RealFi's referrerCode
    query WRITES: the first read for an address mints a code right then, so asking for one enrols that
    wallet in the referral programme. Send issueCode=true only when the user has actually asked for
    their invite link. invitedCount and rewardPoints are real reads and always populated. There is no
    way to APPLY someone else's code, so a client can show results but cannot close the loop.

    Args:
        network (GetReferralsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):
        issue_code (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RealFiReferrals]
    """

    kwargs = _get_kwargs(
        network=network,
        address=address,
        issue_code=issue_code,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetReferralsNetwork | Unset = UNSET,
    address: str,
    issue_code: bool | Unset = False,
) -> RealFiReferrals | None:
    """A wallet's referral results, and optionally its code

     issueCode defaults to FALSE and should stay false on a dashboard fan-out. RealFi's referrerCode
    query WRITES: the first read for an address mints a code right then, so asking for one enrols that
    wallet in the referral programme. Send issueCode=true only when the user has actually asked for
    their invite link. invitedCount and rewardPoints are real reads and always populated. There is no
    way to APPLY someone else's code, so a client can show results but cannot close the loop.

    Args:
        network (GetReferralsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        address (str):
        issue_code (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RealFiReferrals
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            address=address,
            issue_code=issue_code,
        )
    ).parsed
