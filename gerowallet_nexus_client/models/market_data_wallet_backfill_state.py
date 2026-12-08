from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_wallet_backfill_state_backfill import MarketDataWalletBackfillStateBackfill
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataWalletBackfillState")


@_attrs_define
class MarketDataWalletBackfillState:
    """
    Attributes:
        stake_address (None | str | Unset):
        backfill (MarketDataWalletBackfillStateBackfill | Unset): COMPLETE: history indexed. IN_PROGRESS: being fetched.
            FAILED: the last fetch failed and is retried automatically on a call after a cool-down. Example: IN_PROGRESS.
    """

    stake_address: None | str | Unset = UNSET
    backfill: MarketDataWalletBackfillStateBackfill | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        backfill: str | Unset = UNSET
        if not isinstance(self.backfill, Unset):
            backfill = self.backfill.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if backfill is not UNSET:
            field_dict["backfill"] = backfill

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        _backfill = d.pop("backfill", UNSET)
        backfill: MarketDataWalletBackfillStateBackfill | Unset
        if isinstance(_backfill, Unset):
            backfill = UNSET
        else:
            backfill = MarketDataWalletBackfillStateBackfill(_backfill)

        market_data_wallet_backfill_state = cls(
            stake_address=stake_address,
            backfill=backfill,
        )

        market_data_wallet_backfill_state.additional_properties = d
        return market_data_wallet_backfill_state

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
