from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_offer_request import PostOfferRequest
from ...models.post_offer_response import PostOfferResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network: str,
    *,
    body: PostOfferRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/midnight/{network}/swap-offers".format(
            network=quote(str(network), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> PostOfferResponse | None:
    if response.status_code == 200:
        response_200 = PostOfferResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[PostOfferResponse]:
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
    body: PostOfferRequest | Unset = UNSET,
) -> Response[PostOfferResponse]:
    """Post a swap offer

     Takes a MIP-0005 offer string (swapoffer1...). Gives, wants and expiry are derived from the proven
    transaction. 400 {code}: OFFER_INVALID, OFFER_GIVE_ONLY, OFFER_EXPIRED, OFFER_WRONG_NETWORK,
    OFFER_TOO_LARGE.

    Args:
        network (str):
        body (PostOfferRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostOfferResponse]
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
    body: PostOfferRequest | Unset = UNSET,
) -> PostOfferResponse | None:
    """Post a swap offer

     Takes a MIP-0005 offer string (swapoffer1...). Gives, wants and expiry are derived from the proven
    transaction. 400 {code}: OFFER_INVALID, OFFER_GIVE_ONLY, OFFER_EXPIRED, OFFER_WRONG_NETWORK,
    OFFER_TOO_LARGE.

    Args:
        network (str):
        body (PostOfferRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostOfferResponse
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
    body: PostOfferRequest | Unset = UNSET,
) -> Response[PostOfferResponse]:
    """Post a swap offer

     Takes a MIP-0005 offer string (swapoffer1...). Gives, wants and expiry are derived from the proven
    transaction. 400 {code}: OFFER_INVALID, OFFER_GIVE_ONLY, OFFER_EXPIRED, OFFER_WRONG_NETWORK,
    OFFER_TOO_LARGE.

    Args:
        network (str):
        body (PostOfferRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostOfferResponse]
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
    body: PostOfferRequest | Unset = UNSET,
) -> PostOfferResponse | None:
    """Post a swap offer

     Takes a MIP-0005 offer string (swapoffer1...). Gives, wants and expiry are derived from the proven
    transaction. 400 {code}: OFFER_INVALID, OFFER_GIVE_ONLY, OFFER_EXPIRED, OFFER_WRONG_NETWORK,
    OFFER_TOO_LARGE.

    Args:
        network (str):
        body (PostOfferRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostOfferResponse
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            body=body,
        )
    ).parsed
