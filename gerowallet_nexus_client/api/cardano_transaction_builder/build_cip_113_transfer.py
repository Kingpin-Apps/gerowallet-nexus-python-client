from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_cip_113_transfer_network import BuildCip113TransferNetwork
from ...models.cip_113_transfer_request import Cip113TransferRequest
from ...models.cip_113_transfer_response import Cip113TransferResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: Cip113TransferRequest,
    network: BuildCip113TransferNetwork | Unset = UNSET,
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
        "url": "/api/tx/build/cip113-transfer",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Cip113TransferResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = Cip113TransferResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Cip113TransferResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: Cip113TransferRequest,
    network: BuildCip113TransferNetwork | Unset = UNSET,
) -> Response[Cip113TransferResponse | ErrorResponse]:
    """Build an unsigned CIP-113 programmable-token transfer

     Builds a transfer of one CIP-113 programmable token from the wallet's own programmable (PLB) UTxOs
    to a recipient, for client-side verification, signing and submission. Every input and the token's
    registry node are re-read from chain. Supported: preprod and preview, tokens whose transfer logic is
    a reviewed module (dummy, freeze-and-seize). Anything else answers 422 with an errorCode. The
    recipient's tokens are owned by its stake key (base address), its payment key (enterprise address),
    or as given (a PLB address).

    Args:
        network (BuildCip113TransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cip113TransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Cip113TransferResponse | ErrorResponse]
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
    body: Cip113TransferRequest,
    network: BuildCip113TransferNetwork | Unset = UNSET,
) -> Cip113TransferResponse | ErrorResponse | None:
    """Build an unsigned CIP-113 programmable-token transfer

     Builds a transfer of one CIP-113 programmable token from the wallet's own programmable (PLB) UTxOs
    to a recipient, for client-side verification, signing and submission. Every input and the token's
    registry node are re-read from chain. Supported: preprod and preview, tokens whose transfer logic is
    a reviewed module (dummy, freeze-and-seize). Anything else answers 422 with an errorCode. The
    recipient's tokens are owned by its stake key (base address), its payment key (enterprise address),
    or as given (a PLB address).

    Args:
        network (BuildCip113TransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cip113TransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Cip113TransferResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: Cip113TransferRequest,
    network: BuildCip113TransferNetwork | Unset = UNSET,
) -> Response[Cip113TransferResponse | ErrorResponse]:
    """Build an unsigned CIP-113 programmable-token transfer

     Builds a transfer of one CIP-113 programmable token from the wallet's own programmable (PLB) UTxOs
    to a recipient, for client-side verification, signing and submission. Every input and the token's
    registry node are re-read from chain. Supported: preprod and preview, tokens whose transfer logic is
    a reviewed module (dummy, freeze-and-seize). Anything else answers 422 with an errorCode. The
    recipient's tokens are owned by its stake key (base address), its payment key (enterprise address),
    or as given (a PLB address).

    Args:
        network (BuildCip113TransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cip113TransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Cip113TransferResponse | ErrorResponse]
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
    body: Cip113TransferRequest,
    network: BuildCip113TransferNetwork | Unset = UNSET,
) -> Cip113TransferResponse | ErrorResponse | None:
    """Build an unsigned CIP-113 programmable-token transfer

     Builds a transfer of one CIP-113 programmable token from the wallet's own programmable (PLB) UTxOs
    to a recipient, for client-side verification, signing and submission. Every input and the token's
    registry node are re-read from chain. Supported: preprod and preview, tokens whose transfer logic is
    a reviewed module (dummy, freeze-and-seize). Anything else answers 422 with an errorCode. The
    recipient's tokens are owned by its stake key (base address), its payment key (enterprise address),
    or as given (a PLB address).

    Args:
        network (BuildCip113TransferNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (Cip113TransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Cip113TransferResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
