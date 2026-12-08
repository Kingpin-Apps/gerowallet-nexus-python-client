from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.evaluate_transaction_network import EvaluateTransactionNetwork
from ...models.redeemer_eval_dto import RedeemerEvalDto
from ...models.tx_evaluate_request import TxEvaluateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: TxEvaluateRequest,
    network: EvaluateTransactionNetwork | Unset = UNSET,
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
        "url": "/api/transactions/evaluate",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | list[RedeemerEvalDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RedeemerEvalDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | list[RedeemerEvalDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TxEvaluateRequest,
    network: EvaluateTransactionNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[RedeemerEvalDto]]:
    """Evaluate the script execution units of a transaction

     Evaluate a transaction's redeemer execution-unit budgets (script costs) via Ogmios. Returns one
    entry per redeemer with its tag, index and ExUnits. Responds 503 when no evaluation backend is
    configured for the network.

    Args:
        network (EvaluateTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (TxEvaluateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[RedeemerEvalDto]]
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
    body: TxEvaluateRequest,
    network: EvaluateTransactionNetwork | Unset = UNSET,
) -> ErrorResponse | list[RedeemerEvalDto] | None:
    """Evaluate the script execution units of a transaction

     Evaluate a transaction's redeemer execution-unit budgets (script costs) via Ogmios. Returns one
    entry per redeemer with its tag, index and ExUnits. Responds 503 when no evaluation backend is
    configured for the network.

    Args:
        network (EvaluateTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (TxEvaluateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[RedeemerEvalDto]
    """

    return sync_detailed(
        client=client,
        body=body,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TxEvaluateRequest,
    network: EvaluateTransactionNetwork | Unset = UNSET,
) -> Response[ErrorResponse | list[RedeemerEvalDto]]:
    """Evaluate the script execution units of a transaction

     Evaluate a transaction's redeemer execution-unit budgets (script costs) via Ogmios. Returns one
    entry per redeemer with its tag, index and ExUnits. Responds 503 when no evaluation backend is
    configured for the network.

    Args:
        network (EvaluateTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (TxEvaluateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[RedeemerEvalDto]]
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
    body: TxEvaluateRequest,
    network: EvaluateTransactionNetwork | Unset = UNSET,
) -> ErrorResponse | list[RedeemerEvalDto] | None:
    """Evaluate the script execution units of a transaction

     Evaluate a transaction's redeemer execution-unit budgets (script costs) via Ogmios. Returns one
    entry per redeemer with its tag, index and ExUnits. Responds 503 when no evaluation backend is
    configured for the network.

    Args:
        network (EvaluateTransactionNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-
            insensitive. Omit it and the network is taken from the API key. A value that disagrees
            with the key's own network returns 400 Network Mismatch.
        body (TxEvaluateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[RedeemerEvalDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            network=network,
        )
    ).parsed
