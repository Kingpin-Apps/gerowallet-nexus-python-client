from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataMultiWalletPnlRequest")


@_attrs_define
class MarketDataMultiWalletPnlRequest:
    """
    Attributes:
        stake_addresses (list[str] | None | Unset):
    """

    stake_addresses: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_addresses: list[str] | None | Unset
        if isinstance(self.stake_addresses, Unset):
            stake_addresses = UNSET
        elif isinstance(self.stake_addresses, list):
            stake_addresses = self.stake_addresses

        else:
            stake_addresses = self.stake_addresses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_addresses is not UNSET:
            field_dict["stakeAddresses"] = stake_addresses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_stake_addresses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stake_addresses_type_0 = cast(list[str], data)

                return stake_addresses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        stake_addresses = _parse_stake_addresses(d.pop("stakeAddresses", UNSET))

        market_data_multi_wallet_pnl_request = cls(
            stake_addresses=stake_addresses,
        )

        market_data_multi_wallet_pnl_request.additional_properties = d
        return market_data_multi_wallet_pnl_request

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
