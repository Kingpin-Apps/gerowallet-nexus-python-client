from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.market_data_candle_response import MarketDataCandleResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    asset_id: str,
    quote_asset_id: str | Unset = "lovelace",
    resolution: str | Unset = "1h",
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["assetId"] = asset_id

    params["quoteAssetId"] = quote_asset_id

    params["resolution"] = resolution

    params["from"] = from_

    params["to"] = to

    params["currency"] = currency

    params["network"] = network

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/prices/historical/candles",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[MarketDataCandleResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MarketDataCandleResponse.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[MarketDataCandleResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str,
    quote_asset_id: str | Unset = "lovelace",
    resolution: str | Unset = "1h",
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> Response[list[MarketDataCandleResponse]]:
    """OHLCV candles for tokens

    Args:
        asset_id (str):
        quote_asset_id (str | Unset):  Default: 'lovelace'.
        resolution (str | Unset):  Default: '1h'.
        from_ (int | Unset):
        to (int | Unset):
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataCandleResponse]]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        quote_asset_id=quote_asset_id,
        resolution=resolution,
        from_=from_,
        to=to,
        currency=currency,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str,
    quote_asset_id: str | Unset = "lovelace",
    resolution: str | Unset = "1h",
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> list[MarketDataCandleResponse] | None:
    """OHLCV candles for tokens

    Args:
        asset_id (str):
        quote_asset_id (str | Unset):  Default: 'lovelace'.
        resolution (str | Unset):  Default: '1h'.
        from_ (int | Unset):
        to (int | Unset):
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataCandleResponse]
    """

    return sync_detailed(
        client=client,
        asset_id=asset_id,
        quote_asset_id=quote_asset_id,
        resolution=resolution,
        from_=from_,
        to=to,
        currency=currency,
        network=network,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str,
    quote_asset_id: str | Unset = "lovelace",
    resolution: str | Unset = "1h",
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> Response[list[MarketDataCandleResponse]]:
    """OHLCV candles for tokens

    Args:
        asset_id (str):
        quote_asset_id (str | Unset):  Default: 'lovelace'.
        resolution (str | Unset):  Default: '1h'.
        from_ (int | Unset):
        to (int | Unset):
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[MarketDataCandleResponse]]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        quote_asset_id=quote_asset_id,
        resolution=resolution,
        from_=from_,
        to=to,
        currency=currency,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    asset_id: str,
    quote_asset_id: str | Unset = "lovelace",
    resolution: str | Unset = "1h",
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    currency: str | Unset = "ada",
    network: str | Unset = UNSET,
) -> list[MarketDataCandleResponse] | None:
    """OHLCV candles for tokens

    Args:
        asset_id (str):
        quote_asset_id (str | Unset):  Default: 'lovelace'.
        resolution (str | Unset):  Default: '1h'.
        from_ (int | Unset):
        to (int | Unset):
        currency (str | Unset):  Default: 'ada'.
        network (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[MarketDataCandleResponse]
    """

    return (
        await asyncio_detailed(
            client=client,
            asset_id=asset_id,
            quote_asset_id=quote_asset_id,
            resolution=resolution,
            from_=from_,
            to=to,
            currency=currency,
            network=network,
        )
    ).parsed
