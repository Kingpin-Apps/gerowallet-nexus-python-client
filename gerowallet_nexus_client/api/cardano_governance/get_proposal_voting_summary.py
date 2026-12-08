from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_proposal_voting_summary_network import GetProposalVotingSummaryNetwork
from ...models.gov_voting_summary_dto import GovVotingSummaryDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gov_action_id: str,
    *,
    network: GetProposalVotingSummaryNetwork | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/governance/proposals/{gov_action_id}/voting-summary".format(
            gov_action_id=quote(str(gov_action_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> GovVotingSummaryDto | None:
    if response.status_code == 200:
        response_200 = GovVotingSummaryDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GovVotingSummaryDto]:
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
    network: GetProposalVotingSummaryNetwork | Unset = UNSET,
) -> Response[GovVotingSummaryDto]:
    """Get the vote tally for a governance action

     Stake-weighted vote tally (DRep/committee/SPO) for a governance action, sourced from Koios's
    proposal_voting_summary. govActionId is `{txHash}#{index}`; percent-encode the `#` as `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotingSummaryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GovVotingSummaryDto]
    """

    kwargs = _get_kwargs(
        gov_action_id=gov_action_id,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotingSummaryNetwork | Unset = UNSET,
) -> GovVotingSummaryDto | None:
    """Get the vote tally for a governance action

     Stake-weighted vote tally (DRep/committee/SPO) for a governance action, sourced from Koios's
    proposal_voting_summary. govActionId is `{txHash}#{index}`; percent-encode the `#` as `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotingSummaryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GovVotingSummaryDto
    """

    return sync_detailed(
        gov_action_id=gov_action_id,
        client=client,
        network=network,
    ).parsed


async def asyncio_detailed(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotingSummaryNetwork | Unset = UNSET,
) -> Response[GovVotingSummaryDto]:
    """Get the vote tally for a governance action

     Stake-weighted vote tally (DRep/committee/SPO) for a governance action, sourced from Koios's
    proposal_voting_summary. govActionId is `{txHash}#{index}`; percent-encode the `#` as `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotingSummaryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GovVotingSummaryDto]
    """

    kwargs = _get_kwargs(
        gov_action_id=gov_action_id,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gov_action_id: str,
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalVotingSummaryNetwork | Unset = UNSET,
) -> GovVotingSummaryDto | None:
    """Get the vote tally for a governance action

     Stake-weighted vote tally (DRep/committee/SPO) for a governance action, sourced from Koios's
    proposal_voting_summary. govActionId is `{txHash}#{index}`; percent-encode the `#` as `%23`.

    Args:
        gov_action_id (str):
        network (GetProposalVotingSummaryNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GovVotingSummaryDto
    """

    return (
        await asyncio_detailed(
            gov_action_id=gov_action_id,
            client=client,
            network=network,
        )
    ).parsed
