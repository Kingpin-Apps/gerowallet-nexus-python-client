from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rune_balance_dto import RuneBalanceDto


T = TypeVar("T", bound="AddressOrdinalsDto")


@_attrs_define
class AddressOrdinalsDto:
    """
    Attributes:
        address (str | Unset):
        inscriptions (list[str] | Unset):
        outputs (list[str] | Unset):
        runes_balances (list[RuneBalanceDto] | Unset):
        sat_balance (int | Unset):
        source (str | Unset):
    """

    address: str | Unset = UNSET
    inscriptions: list[str] | Unset = UNSET
    outputs: list[str] | Unset = UNSET
    runes_balances: list[RuneBalanceDto] | Unset = UNSET
    sat_balance: int | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        inscriptions: list[str] | Unset = UNSET
        if not isinstance(self.inscriptions, Unset):
            inscriptions = self.inscriptions

        outputs: list[str] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = self.outputs

        runes_balances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.runes_balances, Unset):
            runes_balances = []
            for runes_balances_item_data in self.runes_balances:
                runes_balances_item = runes_balances_item_data.to_dict()
                runes_balances.append(runes_balances_item)

        sat_balance = self.sat_balance

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if inscriptions is not UNSET:
            field_dict["inscriptions"] = inscriptions
        if outputs is not UNSET:
            field_dict["outputs"] = outputs
        if runes_balances is not UNSET:
            field_dict["runesBalances"] = runes_balances
        if sat_balance is not UNSET:
            field_dict["satBalance"] = sat_balance
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rune_balance_dto import RuneBalanceDto

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        inscriptions = cast(list[str], d.pop("inscriptions", UNSET))

        outputs = cast(list[str], d.pop("outputs", UNSET))

        _runes_balances = d.pop("runesBalances", UNSET)
        runes_balances: list[RuneBalanceDto] | Unset = UNSET
        if _runes_balances is not UNSET:
            runes_balances = []
            for runes_balances_item_data in _runes_balances:
                runes_balances_item = RuneBalanceDto.from_dict(runes_balances_item_data)

                runes_balances.append(runes_balances_item)

        sat_balance = d.pop("satBalance", UNSET)

        source = d.pop("source", UNSET)

        address_ordinals_dto = cls(
            address=address,
            inscriptions=inscriptions,
            outputs=outputs,
            runes_balances=runes_balances,
            sat_balance=sat_balance,
            source=source,
        )

        address_ordinals_dto.additional_properties = d
        return address_ordinals_dto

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
