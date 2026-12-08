from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dust_registration_status_dto import DustRegistrationStatusDto
from ...types import UNSET, Response


def _get_kwargs(
    network: str,
    *,
    cardano_reward_address: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cardanoRewardAddress"] = cardano_reward_address

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/midnight/{network}/dust/status".format(
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DustRegistrationStatusDto | None:
    if response.status_code == 200:
        response_200 = DustRegistrationStatusDto.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DustRegistrationStatusDto]:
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
    cardano_reward_address: str,
) -> Response[DustRegistrationStatusDto]:
    """Get DUST registration status

     DUST registration status for a single Cardano reward address: its newest registration, and the NIGHT
    balance, generation rate and DUST capacity of the DUST address it points at. Those figures cover
    every NIGHT UTxO generating to that address (this stake's, other stakes registered to it, and native
    NIGHT), so they are the same for every stake on one address: never add them up.

    Args:
        network (str):
        cardano_reward_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DustRegistrationStatusDto]
    """

    kwargs = _get_kwargs(
        network=network,
        cardano_reward_address=cardano_reward_address,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    cardano_reward_address: str,
) -> DustRegistrationStatusDto | None:
    """Get DUST registration status

     DUST registration status for a single Cardano reward address: its newest registration, and the NIGHT
    balance, generation rate and DUST capacity of the DUST address it points at. Those figures cover
    every NIGHT UTxO generating to that address (this stake's, other stakes registered to it, and native
    NIGHT), so they are the same for every stake on one address: never add them up.

    Args:
        network (str):
        cardano_reward_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DustRegistrationStatusDto
    """

    return sync_detailed(
        network=network,
        client=client,
        cardano_reward_address=cardano_reward_address,
    ).parsed


async def asyncio_detailed(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    cardano_reward_address: str,
) -> Response[DustRegistrationStatusDto]:
    """Get DUST registration status

     DUST registration status for a single Cardano reward address: its newest registration, and the NIGHT
    balance, generation rate and DUST capacity of the DUST address it points at. Those figures cover
    every NIGHT UTxO generating to that address (this stake's, other stakes registered to it, and native
    NIGHT), so they are the same for every stake on one address: never add them up.

    Args:
        network (str):
        cardano_reward_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DustRegistrationStatusDto]
    """

    kwargs = _get_kwargs(
        network=network,
        cardano_reward_address=cardano_reward_address,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network: str,
    *,
    client: AuthenticatedClient | Client,
    cardano_reward_address: str,
) -> DustRegistrationStatusDto | None:
    """Get DUST registration status

     DUST registration status for a single Cardano reward address: its newest registration, and the NIGHT
    balance, generation rate and DUST capacity of the DUST address it points at. Those figures cover
    every NIGHT UTxO generating to that address (this stake's, other stakes registered to it, and native
    NIGHT), so they are the same for every stake on one address: never add them up.

    Args:
        network (str):
        cardano_reward_address (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DustRegistrationStatusDto
    """

    return (
        await asyncio_detailed(
            network=network,
            client=client,
            cardano_reward_address=cardano_reward_address,
        )
    ).parsed
