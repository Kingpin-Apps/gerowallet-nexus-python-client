from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        redeemer_tag (None | str | Unset):
        index (int | None | Unset):
        ex_units (ExUnitsDto | None | Unset):
    """

    redeemer_tag: None | str | Unset = UNSET
    index: int | None | Unset = UNSET
    ex_units: ExUnitsDto | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ex_units_dto import ExUnitsDto

        redeemer_tag: None | str | Unset
        if isinstance(self.redeemer_tag, Unset):
            redeemer_tag = UNSET
        else:
            redeemer_tag = self.redeemer_tag

        index: int | None | Unset
        if isinstance(self.index, Unset):
            index = UNSET
        else:
            index = self.index

        ex_units: dict[str, Any] | None | Unset
        if isinstance(self.ex_units, Unset):
            ex_units = UNSET
        elif isinstance(self.ex_units, ExUnitsDto):
            ex_units = self.ex_units.to_dict()
        else:
            ex_units = self.ex_units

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

        def _parse_redeemer_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        redeemer_tag = _parse_redeemer_tag(d.pop("redeemerTag", UNSET))

        def _parse_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        index = _parse_index(d.pop("index", UNSET))

        def _parse_ex_units(data: object) -> ExUnitsDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ex_units_type_0 = ExUnitsDto.from_dict(data)

                return ex_units_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExUnitsDto | None | Unset, data)

        ex_units = _parse_ex_units(d.pop("exUnits", UNSET))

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
