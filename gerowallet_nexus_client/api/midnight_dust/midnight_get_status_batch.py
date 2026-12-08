from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dust_registration_status_dto import DustRegistrationStatusDto
from ...models.dust_status_batch_request import DustStatusBatchRequest
from ...types import Response


def _get_kwargs(
    network: str,
    *,
    body: DustStatusBatchRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/dust/status/batch".format(
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[DustRegistrationStatusDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = DustRegistrationStatusDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[DustRegistrationStatusDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: DustStatusBatchRequest,
) -> Response[list[DustRegistrationStatusDto]]:
    """Get DUST registration status (batch)

     Batch-fetches DUST registration status for up to 50 reward addresses. Each entry's figures are its
    DUST address's totals (see dust/status), so stakes registered to one address carry the same totals:
    never add them up.

    Args:
        network (str):
        body (DustStatusBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[DustRegistrationStatusDto]]
    """

    kwargs = _get_kwargs(
        network=network,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: DustStatusBatchRequest,
) -> list[DustRegistrationStatusDto] | None:
    """Get DUST registration status (batch)

     Batch-fetches DUST registration status for up to 50 reward addresses. Each entry's figures are its
    DUST address's totals (see dust/status), so stakes registered to one address carry the same totals:
    never add them up.

    Args:
        network (str):
        body (DustStatusBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[DustRegistrationStatusDto]
    """

    return sync_detailed(
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: DustStatusBatchRequest,
) -> Response[list[DustRegistrationStatusDto]]:
    """Get DUST registration status (batch)

     Batch-fetches DUST registration status for up to 50 reward addresses. Each entry's figures are its
    DUST address's totals (see dust/status), so stakes registered to one address carry the same totals:
    never add them up.

    Args:
        network (str):
        body (DustStatusBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[DustRegistrationStatusDto]]
    """

    kwargs = _get_kwargs(
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    body: DustStatusBatchRequest,
) -> list[DustRegistrationStatusDto] | None:
    """Get DUST registration status (batch)

     Batch-fetches DUST registration status for up to 50 reward addresses. Each entry's figures are its
    DUST address's totals (see dust/status), so stakes registered to one address carry the same totals:
    never add them up.

    Args:
        network (str):
        body (DustStatusBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[DustRegistrationStatusDto]
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
