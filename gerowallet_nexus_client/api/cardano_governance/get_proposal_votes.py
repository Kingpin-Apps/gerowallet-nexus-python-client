from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_proposal_votes_network import GetProposalVotesNetwork
from ...models.page_dto_gov_vote_dto import PageDtoGovVoteDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gov_action_id: str,
    *,
    network: GetProposalVotesNetwork | Unset = UNSET,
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
        "url": "/api/governance/proposals/{gov_action_id}/votes".format(
            gov_action_id=quote(str(gov_action_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> PageDtoGovVoteDto | None:
    if response.status_code == 200:
        response_200 = PageDtoGovVoteDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[PageDtoGovVoteDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[PageDtoGovVoteDto]:
    """List the votes on a Cardano governance action

     Votes cast on a governance action. govActionId is `{txHash}#{index}`; percent-encode the `#` as
    `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageDtoGovVoteDto]
    """

    kwargs = _get_kwargs(
        gov_action_id=gov_action_id,
        network=network,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> PageDtoGovVoteDto | None:
    """List the votes on a Cardano governance action

     Votes cast on a governance action. govActionId is `{txHash}#{index}`; percent-encode the `#` as
    `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageDtoGovVoteDto
    """

    return sync_detailed(
        gov_action_id=gov_action_id,
        client=client,
        network=network,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[PageDtoGovVoteDto]:
    """List the votes on a Cardano governance action

     Votes cast on a governance action. govActionId is `{txHash}#{index}`; percent-encode the `#` as
    `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageDtoGovVoteDto]
    """

    kwargs = _get_kwargs(
        gov_action_id=gov_action_id,
        network=network,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotesNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> PageDtoGovVoteDto | None:
    """List the votes on a Cardano governance action

     Votes cast on a governance action. govActionId is `{txHash}#{index}`; percent-encode the `#` as
    `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageDtoGovVoteDto
    """

    return (
        await asyncio_detailed(
            gov_action_id=gov_action_id,
            client=client,
            network=network,
            page=page,
            page_size=page_size,
        )
    ).parsed
