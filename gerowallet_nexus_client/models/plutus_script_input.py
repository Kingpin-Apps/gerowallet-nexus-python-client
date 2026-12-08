from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.datum import Datum
    from ..models.plutus_script_redeemer import PlutusScriptRedeemer
    from ..models.tx_input_ref import TxInputRef


T = TypeVar("T", bound="PlutusScriptInput")


@_attrs_define
class PlutusScriptInput:
    """
    Attributes:
        redeemer (None | PlutusScriptRedeemer | Unset):
        datum (Datum | None | Unset):
        input_index (int | None | Unset):
        input_ref (None | TxInputRef | Unset):
    """

    redeemer: None | PlutusScriptRedeemer | Unset = UNSET
    datum: Datum | None | Unset = UNSET
    input_index: int | None | Unset = UNSET
    input_ref: None | TxInputRef | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.datum import Datum
        from ..models.plutus_script_redeemer import PlutusScriptRedeemer
        from ..models.tx_input_ref import TxInputRef

        redeemer: dict[str, Any] | None | Unset
        if isinstance(self.redeemer, Unset):
            redeemer = UNSET
        elif isinstance(self.redeemer, PlutusScriptRedeemer):
            redeemer = self.redeemer.to_dict()
        else:
            redeemer = self.redeemer

        datum: dict[str, Any] | None | Unset
        if isinstance(self.datum, Unset):
            datum = UNSET
        elif isinstance(self.datum, Datum):
            datum = self.datum.to_dict()
        else:
            datum = self.datum

        input_index: int | None | Unset
        if isinstance(self.input_index, Unset):
            input_index = UNSET
        else:
            input_index = self.input_index

        input_ref: dict[str, Any] | None | Unset
        if isinstance(self.input_ref, Unset):
            input_ref = UNSET
        elif isinstance(self.input_ref, TxInputRef):
            input_ref = self.input_ref.to_dict()
        else:
            input_ref = self.input_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if redeemer is not UNSET:
            field_dict["redeemer"] = redeemer
        if datum is not UNSET:
            field_dict["datum"] = datum
        if input_index is not UNSET:
            field_dict["input_index"] = input_index
        if input_ref is not UNSET:
            field_dict["input_ref"] = input_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datum import Datum
        from ..models.plutus_script_redeemer import PlutusScriptRedeemer
        from ..models.tx_input_ref import TxInputRef

        d = dict(src_dict)

        def _parse_redeemer(data: object) -> None | PlutusScriptRedeemer | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                redeemer_type_0 = PlutusScriptRedeemer.from_dict(data)

                return redeemer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlutusScriptRedeemer | Unset, data)

        redeemer = _parse_redeemer(d.pop("redeemer", UNSET))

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

        def _parse_input_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        input_index = _parse_input_index(d.pop("input_index", UNSET))

        def _parse_input_ref(data: object) -> None | TxInputRef | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_ref_type_0 = TxInputRef.from_dict(data)

                return input_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TxInputRef | Unset, data)

        input_ref = _parse_input_ref(d.pop("input_ref", UNSET))

        plutus_script_input = cls(
            redeemer=redeemer,
            datum=datum,
            input_index=input_index,
            input_ref=input_ref,
        )

        plutus_script_input.additional_properties = d
        return plutus_script_input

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
