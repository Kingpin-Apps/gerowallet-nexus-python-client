from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ex_units_dto import ExUnitsDto


T = TypeVar("T", bound="RedeemerEvalDto")


@_attrs_define
class RedeemerEvalDto:
    """
    Attributes:
        redeemer_tag (str | Unset):
        index (int | Unset):
        ex_units (ExUnitsDto | Unset):
    """

    redeemer_tag: str | Unset = UNSET
    index: int | Unset = UNSET
    ex_units: ExUnitsDto | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        redeemer_tag = self.redeemer_tag

        index = self.index

        ex_units: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ex_units, Unset):
            ex_units = self.ex_units.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if redeemer_tag is not UNSET:
            field_dict["redeemerTag"] = redeemer_tag
        if index is not UNSET:
            field_dict["index"] = index
        if ex_units is not UNSET:
            field_dict["exUnits"] = ex_units

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ex_units_dto import ExUnitsDto

        d = dict(src_dict)
        redeemer_tag = d.pop("redeemerTag", UNSET)

        index = d.pop("index", UNSET)

        _ex_units = d.pop("exUnits", UNSET)
        ex_units: ExUnitsDto | Unset
        if isinstance(_ex_units, Unset):
            ex_units = UNSET
        else:
            ex_units = ExUnitsDto.from_dict(_ex_units)

        redeemer_eval_dto = cls(
            redeemer_tag=redeemer_tag,
            index=index,
            ex_units=ex_units,
        )

        redeemer_eval_dto.additional_properties = d
        return redeemer_eval_dto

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
