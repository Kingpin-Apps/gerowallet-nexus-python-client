from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuneTermsDto")


@_attrs_define
class RuneTermsDto:
    """
    Attributes:
        amount (int | None | Unset):
        cap (int | None | Unset):
        height_start (int | None | Unset):
        height_end (int | None | Unset):
        offset_start (int | None | Unset):
        offset_end (int | None | Unset):
    """

    amount: int | None | Unset = UNSET
    cap: int | None | Unset = UNSET
    height_start: int | None | Unset = UNSET
    height_end: int | None | Unset = UNSET
    offset_start: int | None | Unset = UNSET
    offset_end: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount: int | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        cap: int | None | Unset
        if isinstance(self.cap, Unset):
            cap = UNSET
        else:
            cap = self.cap

        height_start: int | None | Unset
        if isinstance(self.height_start, Unset):
            height_start = UNSET
        else:
            height_start = self.height_start

        height_end: int | None | Unset
        if isinstance(self.height_end, Unset):
            height_end = UNSET
        else:
            height_end = self.height_end

        offset_start: int | None | Unset
        if isinstance(self.offset_start, Unset):
            offset_start = UNSET
        else:
            offset_start = self.offset_start

        offset_end: int | None | Unset
        if isinstance(self.offset_end, Unset):
            offset_end = UNSET
        else:
            offset_end = self.offset_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if cap is not UNSET:
            field_dict["cap"] = cap
        if height_start is not UNSET:
            field_dict["heightStart"] = height_start
        if height_end is not UNSET:
            field_dict["heightEnd"] = height_end
        if offset_start is not UNSET:
            field_dict["offsetStart"] = offset_start
        if offset_end is not UNSET:
            field_dict["offsetEnd"] = offset_end

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_cap(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cap = _parse_cap(d.pop("cap", UNSET))

        def _parse_height_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height_start = _parse_height_start(d.pop("heightStart", UNSET))

        def _parse_height_end(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height_end = _parse_height_end(d.pop("heightEnd", UNSET))

        def _parse_offset_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offset_start = _parse_offset_start(d.pop("offsetStart", UNSET))

        def _parse_offset_end(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offset_end = _parse_offset_end(d.pop("offsetEnd", UNSET))

        rune_terms_dto = cls(
            amount=amount,
            cap=cap,
            height_start=height_start,
            height_end=height_end,
            offset_start=offset_start,
            offset_end=offset_end,
        )

        rune_terms_dto.additional_properties = d
        return rune_terms_dto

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
