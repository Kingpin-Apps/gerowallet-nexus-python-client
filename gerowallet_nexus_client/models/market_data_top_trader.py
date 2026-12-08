from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTopTrader")


@_attrs_define
class MarketDataTopTrader:
    """
    Attributes:
        rank (int | Unset):
        owner_pkh (str | Unset):
        wallet_address (str | Unset):
        wallet_type (str | Unset):
        trade_count (int | Unset):
        buy_count (int | Unset):
        sell_count (int | Unset):
    """

    rank: int | Unset = UNSET
    owner_pkh: str | Unset = UNSET
    wallet_address: str | Unset = UNSET
    wallet_type: str | Unset = UNSET
    trade_count: int | Unset = UNSET
    buy_count: int | Unset = UNSET
    sell_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        owner_pkh = self.owner_pkh

        wallet_address = self.wallet_address

        wallet_type = self.wallet_type

        trade_count = self.trade_count

        buy_count = self.buy_count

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
        rank = d.pop("rank", UNSET)

        owner_pkh = d.pop("ownerPkh", UNSET)

        wallet_address = d.pop("walletAddress", UNSET)

        wallet_type = d.pop("walletType", UNSET)

        trade_count = d.pop("tradeCount", UNSET)

        buy_count = d.pop("buyCount", UNSET)

        sell_count = d.pop("sellCount", UNSET)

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
