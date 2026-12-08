from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        fee (None | str | Unset):
        unit (None | Unit | Unset):
        datum (Datum | None | Unset):
        index (int | None | Unset):
    """

    purpose: PlutusScriptRedeemerPurpose | Unset = UNSET
    fee: None | str | Unset = UNSET
    unit: None | Unit | Unset = UNSET
    datum: Datum | None | Unset = UNSET
    index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.datum import Datum
        from ..models.unit import Unit

        purpose: str | Unset = UNSET
        if not isinstance(self.purpose, Unset):
            purpose = self.purpose.value

        fee: None | str | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        else:
            fee = self.fee

        unit: dict[str, Any] | None | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        elif isinstance(self.unit, Unit):
            unit = self.unit.to_dict()
        else:
            unit = self.unit

        datum: dict[str, Any] | None | Unset
        if isinstance(self.datum, Unset):
            datum = UNSET
        elif isinstance(self.datum, Datum):
            datum = self.datum.to_dict()
        else:
            datum = self.datum

        index: int | None | Unset
        if isinstance(self.index, Unset):
            index = UNSET
        else:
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

        def _parse_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_unit(data: object) -> None | Unit | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_type_0 = Unit.from_dict(data)

                return unit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unit | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_datum(data: object) -> Datum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                datum_type_0 = Datum.from_dict(data)

                return datum_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Datum | None | Unset, data)

        datum = _parse_datum(d.pop("datum", UNSET))

        def _parse_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        index = _parse_index(d.pop("index", UNSET))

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
