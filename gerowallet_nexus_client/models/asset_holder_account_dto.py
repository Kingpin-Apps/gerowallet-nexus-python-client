from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetHolderAccountDto")


@_attrs_define
class AssetHolderAccountDto:
    """A holding grouped by stake account, or by payment address when there is no stake part

    Attributes:
        stake_address (str | Unset): Stake address of the holding account; absent for holdings with no stake part
            Example: stake1uy597lh5vqm70ltp7px3ndx2h0rl7lp207p8nggl2ppz49gdcy6s9.
        address (str | Unset): Payment address, present only for holdings that carry no stake part Example:
            addr1v9nkkm4dwrjzptvsw3ngzcjy6nnkm8jjqsu5xtqzxk8vxjcm5tqcq.
        quantity (str | Unset): Total quantity held, as a string to avoid precision loss Example: 1250000000.
    """

    stake_address: str | Unset = UNSET
    address: str | Unset = UNSET
    quantity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        address = self.address

        quantity = self.quantity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if address is not UNSET:
            field_dict["address"] = address
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        address = d.pop("address", UNSET)

        quantity = d.pop("quantity", UNSET)

        asset_holder_account_dto = cls(
            stake_address=stake_address,
            address=address,
            quantity=quantity,
        )

        asset_holder_account_dto.additional_properties = d
        return asset_holder_account_dto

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
