from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTopTrader")


@_attrs_define
class MarketDataTopTrader:
    """
    Attributes:
        rank (int | None | Unset):
        owner_pkh (None | str | Unset):
        wallet_address (None | str | Unset):
        wallet_type (None | str | Unset):
        trade_count (int | None | Unset):
        buy_count (int | None | Unset):
        sell_count (int | None | Unset):
    """

    rank: int | None | Unset = UNSET
    owner_pkh: None | str | Unset = UNSET
    wallet_address: None | str | Unset = UNSET
    wallet_type: None | str | Unset = UNSET
    trade_count: int | None | Unset = UNSET
    buy_count: int | None | Unset = UNSET
    sell_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank: int | None | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        owner_pkh: None | str | Unset
        if isinstance(self.owner_pkh, Unset):
            owner_pkh = UNSET
        else:
            owner_pkh = self.owner_pkh

        wallet_address: None | str | Unset
        if isinstance(self.wallet_address, Unset):
            wallet_address = UNSET
        else:
            wallet_address = self.wallet_address

        wallet_type: None | str | Unset
        if isinstance(self.wallet_type, Unset):
            wallet_type = UNSET
        else:
            wallet_type = self.wallet_type

        trade_count: int | None | Unset
        if isinstance(self.trade_count, Unset):
            trade_count = UNSET
        else:
            trade_count = self.trade_count

        buy_count: int | None | Unset
        if isinstance(self.buy_count, Unset):
            buy_count = UNSET
        else:
            buy_count = self.buy_count

        sell_count: int | None | Unset
        if isinstance(self.sell_count, Unset):
            sell_count = UNSET
        else:
            sell_count = self.sell_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rank is not UNSET:
            field_dict["rank"] = rank
        if owner_pkh is not UNSET:
            field_dict["ownerPkh"] = owner_pkh
        if wallet_address is not UNSET:
            field_dict["walletAddress"] = wallet_address
        if wallet_type is not UNSET:
            field_dict["walletType"] = wallet_type
        if trade_count is not UNSET:
            field_dict["tradeCount"] = trade_count
        if buy_count is not UNSET:
            field_dict["buyCount"] = buy_count
        if sell_count is not UNSET:
            field_dict["sellCount"] = sell_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))

        def _parse_owner_pkh(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_pkh = _parse_owner_pkh(d.pop("ownerPkh", UNSET))

        def _parse_wallet_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wallet_address = _parse_wallet_address(d.pop("walletAddress", UNSET))

        def _parse_wallet_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wallet_type = _parse_wallet_type(d.pop("walletType", UNSET))

        def _parse_trade_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trade_count = _parse_trade_count(d.pop("tradeCount", UNSET))

        def _parse_buy_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        buy_count = _parse_buy_count(d.pop("buyCount", UNSET))

        def _parse_sell_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sell_count = _parse_sell_count(d.pop("sellCount", UNSET))

        market_data_top_trader = cls(
            rank=rank,
            owner_pkh=owner_pkh,
            wallet_address=wallet_address,
            wallet_type=wallet_type,
            trade_count=trade_count,
            buy_count=buy_count,
            sell_count=sell_count,
        )

        market_data_top_trader.additional_properties = d
        return market_data_top_trader

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
