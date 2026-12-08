from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_dto_d_rep_dto import PageDtoDRepDto
from ...models.search_governance_d_reps_network import SearchGovernanceDRepsNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: SearchGovernanceDRepsNetwork | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = "votingPower",
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    has_metadata: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params["search"] = search

    params["status"] = status

    params["sort"] = sort

    params["page"] = page

    params["pageSize"] = page_size

    params["hasMetadata"] = has_metadata

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/governance/dreps",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> PageDtoDRepDto | None:
    if response.status_code == 200:
        response_200 = PageDtoDRepDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[PageDtoDRepDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: SearchGovernanceDRepsNetwork | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = "votingPower",
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    has_metadata: bool | Unset = False,
) -> Response[PageDtoDRepDto]:
    """Search Cardano DReps with metadata filters

     Browse/search registered DReps ordered by voting power (default). Set hasMetadata=true to filter to
    DReps with resolved off-chain metadata (name/image); this triggers a bounded server-side over-fetch
    and does not report a total count. `imageUrl` is the image the DRep published in its CIP-119
    metadata. In this list it is null when the published value is longer than 2,048 characters, which in
    practice is an image embedded as a `data:` URI. `givenName` is null when the published name is
    longer than 256 characters. `GET /api/governance/dreps/{drepId}` returns both in full.

    Args:
        network (SearchGovernanceDRepsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        search (str | Unset):
        status (str | Unset):
        sort (str | Unset):  Default: 'votingPower'.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        has_metadata (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageDtoDRepDto]
    """

    kwargs = _get_kwargs(
        network=network,
        search=search,
        status=status,
        sort=sort,
        page=page,
        page_size=page_size,
        has_metadata=has_metadata,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    network: SearchGovernanceDRepsNetwork | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = "votingPower",
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    has_metadata: bool | Unset = False,
) -> PageDtoDRepDto | None:
    """Search Cardano DReps with metadata filters

     Browse/search registered DReps ordered by voting power (default). Set hasMetadata=true to filter to
    DReps with resolved off-chain metadata (name/image); this triggers a bounded server-side over-fetch
    and does not report a total count. `imageUrl` is the image the DRep published in its CIP-119
    metadata. In this list it is null when the published value is longer than 2,048 characters, which in
    practice is an image embedded as a `data:` URI. `givenName` is null when the published name is
    longer than 256 characters. `GET /api/governance/dreps/{drepId}` returns both in full.

    Args:
        network (SearchGovernanceDRepsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        search (str | Unset):
        status (str | Unset):
        sort (str | Unset):  Default: 'votingPower'.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        has_metadata (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageDtoDRepDto
    """

    return sync_detailed(
        client=client,
        network=network,
        search=search,
        status=status,
        sort=sort,
        page=page,
        page_size=page_size,
        has_metadata=has_metadata,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: SearchGovernanceDRepsNetwork | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = "votingPower",
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    has_metadata: bool | Unset = False,
) -> Response[PageDtoDRepDto]:
    """Search Cardano DReps with metadata filters

     Browse/search registered DReps ordered by voting power (default). Set hasMetadata=true to filter to
    DReps with resolved off-chain metadata (name/image); this triggers a bounded server-side over-fetch
    and does not report a total count. `imageUrl` is the image the DRep published in its CIP-119
    metadata. In this list it is null when the published value is longer than 2,048 characters, which in
    practice is an image embedded as a `data:` URI. `givenName` is null when the published name is
    longer than 256 characters. `GET /api/governance/dreps/{drepId}` returns both in full.

    Args:
        network (SearchGovernanceDRepsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        search (str | Unset):
        status (str | Unset):
        sort (str | Unset):  Default: 'votingPower'.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        has_metadata (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageDtoDRepDto]
    """

    kwargs = _get_kwargs(
        network=network,
        search=search,
        status=status,
        sort=sort,
        page=page,
        page_size=page_size,
        has_metadata=has_metadata,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: SearchGovernanceDRepsNetwork | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = "votingPower",
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    has_metadata: bool | Unset = False,
) -> PageDtoDRepDto | None:
    """Search Cardano DReps with metadata filters

     Browse/search registered DReps ordered by voting power (default). Set hasMetadata=true to filter to
    DReps with resolved off-chain metadata (name/image); this triggers a bounded server-side over-fetch
    and does not report a total count. `imageUrl` is the image the DRep published in its CIP-119
    metadata. In this list it is null when the published value is longer than 2,048 characters, which in
    practice is an image embedded as a `data:` URI. `givenName` is null when the published name is
    longer than 256 characters. `GET /api/governance/dreps/{drepId}` returns both in full.

    Args:
        network (SearchGovernanceDRepsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        search (str | Unset):
        status (str | Unset):
        sort (str | Unset):  Default: 'votingPower'.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        has_metadata (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageDtoDRepDto
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            search=search,
            status=status,
            sort=sort,
            page=page,
            page_size=page_size,
            has_metadata=has_metadata,
        )
    ).parsed
