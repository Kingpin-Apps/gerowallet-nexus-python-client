from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.d_rep_votes_page_dto import DRepVotesPageDto
from ...models.get_d_rep_votes_network import GetDRepVotesNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    drep_id: str,
    *,
    network: GetDRepVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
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
        "url": "/api/governance/dreps/{drep_id}/votes".format(
            drep_id=quote(str(drep_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DRepVotesPageDto | None:
    if response.status_code == 200:
        response_200 = DRepVotesPageDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DRepVotesPageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetDRepVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
) -> Response[DRepVotesPageDto]:
    """Query the votes cast by a Cardano DRep

     Governance votes cast by this DRep, with Yes/No/Abstain tallies.

    Args:
        drep_id (str):
        network (GetDRepVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRepVotesPageDto]
    """

    kwargs = _get_kwargs(
        drep_id=drep_id,
        network=network,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetDRepVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
) -> DRepVotesPageDto | None:
    """Query the votes cast by a Cardano DRep

     Governance votes cast by this DRep, with Yes/No/Abstain tallies.

    Args:
        drep_id (str):
        network (GetDRepVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRepVotesPageDto
    """

    return sync_detailed(
        drep_id=drep_id,
        client=client,
        network=network,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetDRepVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
) -> Response[DRepVotesPageDto]:
    """Query the votes cast by a Cardano DRep

     Governance votes cast by this DRep, with Yes/No/Abstain tallies.

    Args:
        drep_id (str):
        network (GetDRepVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRepVotesPageDto]
    """

    kwargs = _get_kwargs(
        drep_id=drep_id,
        network=network,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetDRepVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
) -> DRepVotesPageDto | None:
    """Query the votes cast by a Cardano DRep

     Governance votes cast by this DRep, with Yes/No/Abstain tallies.

    Args:
        drep_id (str):
        network (GetDRepVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRepVotesPageDto
    """

    return (
        await asyncio_detailed(
            drep_id=drep_id,
            client=client,
            network=network,
            page=page,
            page_size=page_size,
        )
    ).parsed
