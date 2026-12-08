from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bulk_datums_request import BulkDatumsRequest
from ...models.bulk_datums_response_dto import BulkDatumsResponseDto
from ...models.error_response import ErrorResponse
from ...models.get_datums_by_hashes_network import GetDatumsByHashesNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BulkDatumsRequest,
    network: GetDatumsByHashesNetwork | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_network: str | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = network.value

    params["network"] = json_network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/scripts/datums",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BulkDatumsResponseDto | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BulkDatumsResponseDto.from_dict(response.json())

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
) -> Response[BulkDatumsResponseDto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDatumsRequest,
    network: GetDatumsByHashesNetwork | Unset = UNSET,
) -> Response[BulkDatumsResponseDto | ErrorResponse]:
    """Get many Plutus datums by hash in one call

     Resolve up to 100 datums in one call. Every requested hash is a key of the response's data object,
    in request order; a hash with no datum on chain maps to null rather than being dropped, so the
    response can be read against the request without re-deriving it. Values are the same hex CBOR the
    single-datum endpoint returns under 'cbor'. The best-effort JSON decode is not included: it is per-
    datum CPU that would dominate a batch this endpoint exists to keep cheap. Served by one YACI direct-
    SQL query; hashes YACI does not have are then looked up in one batch call to the next provider
    (Koios), so null means no provider returned a datum for that hash.

    Args:
        network (GetDatumsByHashesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkDatumsRequest): Bulk datum lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkDatumsResponseDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDatumsRequest,
    network: GetDatumsByHashesNetwork | Unset = UNSET,
) -> BulkDatumsResponseDto | ErrorResponse | None:
    """Get many Plutus datums by hash in one call

     Resolve up to 100 datums in one call. Every requested hash is a key of the response's data object,
    in request order; a hash with no datum on chain maps to null rather than being dropped, so the
    response can be read against the request without re-deriving it. Values are the same hex CBOR the
    single-datum endpoint returns under 'cbor'. The best-effort JSON decode is not included: it is per-
    datum CPU that would dominate a batch this endpoint exists to keep cheap. Served by one YACI direct-
    SQL query; hashes YACI does not have are then looked up in one batch call to the next provider
    (Koios), so null means no provider returned a datum for that hash.

    Args:
        network (GetDatumsByHashesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkDatumsRequest): Bulk datum lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkDatumsResponseDto | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDatumsRequest,
    network: GetDatumsByHashesNetwork | Unset = UNSET,
) -> Response[BulkDatumsResponseDto | ErrorResponse]:
    """Get many Plutus datums by hash in one call

     Resolve up to 100 datums in one call. Every requested hash is a key of the response's data object,
    in request order; a hash with no datum on chain maps to null rather than being dropped, so the
    response can be read against the request without re-deriving it. Values are the same hex CBOR the
    single-datum endpoint returns under 'cbor'. The best-effort JSON decode is not included: it is per-
    datum CPU that would dominate a batch this endpoint exists to keep cheap. Served by one YACI direct-
    SQL query; hashes YACI does not have are then looked up in one batch call to the next provider
    (Koios), so null means no provider returned a datum for that hash.

    Args:
        network (GetDatumsByHashesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkDatumsRequest): Bulk datum lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkDatumsResponseDto | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BulkDatumsRequest,
    network: GetDatumsByHashesNetwork | Unset = UNSET,
) -> BulkDatumsResponseDto | ErrorResponse | None:
    """Get many Plutus datums by hash in one call

     Resolve up to 100 datums in one call. Every requested hash is a key of the response's data object,
    in request order; a hash with no datum on chain maps to null rather than being dropped, so the
    response can be read against the request without re-deriving it. Values are the same hex CBOR the
    single-datum endpoint returns under 'cbor'. The best-effort JSON decode is not included: it is per-
    datum CPU that would dominate a batch this endpoint exists to keep cheap. Served by one YACI direct-
    SQL query; hashes YACI does not have are then looked up in one batch call to the next provider
    (Koios), so null means no provider returned a datum for that hash.

    Args:
        network (GetDatumsByHashesNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (BulkDatumsRequest): Bulk datum lookup request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkDatumsResponseDto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
