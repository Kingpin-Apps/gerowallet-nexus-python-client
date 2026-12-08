from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_metadata_labels_network import GetMetadataLabelsNetwork
from ...models.metadata_label_dto import MetadataLabelDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    network: GetMetadataLabelsNetwork | Unset = UNSET,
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
        "url": "/api/metadata/txs/labels",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[MetadataLabelDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MetadataLabelDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[MetadataLabelDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetMetadataLabelsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[MetadataLabelDto]]:
    """List transaction metadata labels in use

     List distinct transaction metadata labels seen on-chain, paginated. `cip10` and `count` are best-
    effort and may be null depending on the serving provider.

    Args:
        network (GetMetadataLabelsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[MetadataLabelDto]]
    """

    kwargs = _get_kwargs(
        network=network,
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
    network: GetMetadataLabelsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[MetadataLabelDto] | None:
    """List transaction metadata labels in use

     List distinct transaction metadata labels seen on-chain, paginated. `cip10` and `count` are best-
    effort and may be null depending on the serving provider.

    Args:
        network (GetMetadataLabelsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[MetadataLabelDto]
    """

    return sync_detailed(
        client=client,
        network=network,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    network: GetMetadataLabelsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> Response[ErrorResponse | list[MetadataLabelDto]]:
    """List transaction metadata labels in use

     List distinct transaction metadata labels seen on-chain, paginated. `cip10` and `count` are best-
    effort and may be null depending on the serving provider.

    Args:
        network (GetMetadataLabelsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[MetadataLabelDto]]
    """

    kwargs = _get_kwargs(
        network=network,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    network: GetMetadataLabelsNetwork | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 100,
) -> ErrorResponse | list[MetadataLabelDto] | None:
    """List transaction metadata labels in use

     List distinct transaction metadata labels seen on-chain, paginated. `cip10` and `count` are best-
    effort and may be null depending on the serving provider.

    Args:
        network (GetMetadataLabelsNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[MetadataLabelDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            network=network,
            page=page,
            page_size=page_size,
        )
    ).parsed
