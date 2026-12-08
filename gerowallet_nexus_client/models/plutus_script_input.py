from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        redeemer (PlutusScriptRedeemer | Unset):
        datum (Datum | Unset):
        input_index (int | Unset):
        input_ref (TxInputRef | Unset):
    """

    redeemer: PlutusScriptRedeemer | Unset = UNSET
    datum: Datum | Unset = UNSET
    input_index: int | Unset = UNSET
    input_ref: TxInputRef | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        redeemer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.redeemer, Unset):
            redeemer = self.redeemer.to_dict()

        datum: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datum, Unset):
            datum = self.datum.to_dict()

        input_index = self.input_index

        input_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_ref, Unset):
            input_ref = self.input_ref.to_dict()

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
        _redeemer = d.pop("redeemer", UNSET)
        redeemer: PlutusScriptRedeemer | Unset
        if isinstance(_redeemer, Unset):
            redeemer = UNSET
        else:
            redeemer = PlutusScriptRedeemer.from_dict(_redeemer)

        _datum = d.pop("datum", UNSET)
        datum: Datum | Unset
        if isinstance(_datum, Unset):
            datum = UNSET
        else:
            datum = Datum.from_dict(_datum)

        input_index = d.pop("input_index", UNSET)

        _input_ref = d.pop("input_ref", UNSET)
        input_ref: TxInputRef | Unset
        if isinstance(_input_ref, Unset):
            input_ref = UNSET
        else:
            input_ref = TxInputRef.from_dict(_input_ref)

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
