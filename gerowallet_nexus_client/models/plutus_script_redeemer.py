from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.plutus_script_redeemer_purpose import PlutusScriptRedeemerPurpose
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.datum import Datum
    from ..models.unit import Unit


T = TypeVar("T", bound="PlutusScriptRedeemer")


@_attrs_define
class PlutusScriptRedeemer:
    """
    Attributes:
        purpose (PlutusScriptRedeemerPurpose | Unset):
        fee (str | Unset):
        unit (Unit | Unset):
        datum (Datum | Unset):
        index (int | Unset):
    """

    purpose: PlutusScriptRedeemerPurpose | Unset = UNSET
    fee: str | Unset = UNSET
    unit: Unit | Unset = UNSET
    datum: Datum | Unset = UNSET
    index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        purpose: str | Unset = UNSET
        if not isinstance(self.purpose, Unset):
            purpose = self.purpose.value

        fee = self.fee

        unit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.to_dict()

        datum: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datum, Unset):
            datum = self.datum.to_dict()

        index = self.index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if fee is not UNSET:
            field_dict["fee"] = fee
        if unit is not UNSET:
            field_dict["unit"] = unit
        if datum is not UNSET:
            field_dict["datum"] = datum
        if index is not UNSET:
            field_dict["index"] = index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datum import Datum
        from ..models.unit import Unit

        d = dict(src_dict)
        _purpose = d.pop("purpose", UNSET)
        purpose: PlutusScriptRedeemerPurpose | Unset
        if isinstance(_purpose, Unset):
            purpose = UNSET
        else:
            purpose = PlutusScriptRedeemerPurpose(_purpose)

        fee = d.pop("fee", UNSET)

        _unit = d.pop("unit", UNSET)
        unit: Unit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = Unit.from_dict(_unit)

        _datum = d.pop("datum", UNSET)
        datum: Datum | Unset
        if isinstance(_datum, Unset):
            datum = UNSET
        else:
            datum = Datum.from_dict(_datum)

        index = d.pop("index", UNSET)

        plutus_script_redeemer = cls(
            purpose=purpose,
            fee=fee,
            unit=unit,
            datum=datum,
            index=index,
        )

        plutus_script_redeemer.additional_properties = d
        return plutus_script_redeemer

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
