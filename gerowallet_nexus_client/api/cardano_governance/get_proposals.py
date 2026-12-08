from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_proposals_network import GetProposalsNetwork
from ...models.page_dto_gov_proposal_dto import PageDtoGovProposalDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetProposalsNetwork | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["type"] = type_

    params["status"] = status

    params["page"] = page

    params["pageSize"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/governance/proposals",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> PageDtoGovProposalDto | None:
    if response.status_code == 200:
        response_200 = PageDtoGovProposalDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PageDtoGovProposalDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalsNetwork | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
) -> Response[PageDtoGovProposalDto]:
    """List Cardano governance actions and proposals

     Browse/search on-chain governance actions (proposals).

    Args:
        network (GetProposalsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        type_ (str | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageDtoGovProposalDto]
    """

    kwargs = _get_kwargs(
        network=network,
        type_=type_,
        status=status,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalsNetwork | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
) -> PageDtoGovProposalDto | None:
    """List Cardano governance actions and proposals

     Browse/search on-chain governance actions (proposals).

    Args:
        network (GetProposalsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        type_ (str | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageDtoGovProposalDto
    """

    return sync_detailed(
        client=client,
        network=network,
        type_=type_,
        status=status,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalsNetwork | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
) -> Response[PageDtoGovProposalDto]:
    """List Cardano governance actions and proposals

     Browse/search on-chain governance actions (proposals).

    Args:
        network (GetProposalsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        type_ (str | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageDtoGovProposalDto]
    """

    kwargs = _get_kwargs(
        network=network,
        type_=type_,
        status=status,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetProposalsNetwork | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
) -> PageDtoGovProposalDto | None:
    """List Cardano governance actions and proposals

     Browse/search on-chain governance actions (proposals).

    Args:
        network (GetProposalsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        type_ (str | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageDtoGovProposalDto
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            type_=type_,
            status=status,
            page=page,
            page_size=page_size,
        )
    ).parsed
