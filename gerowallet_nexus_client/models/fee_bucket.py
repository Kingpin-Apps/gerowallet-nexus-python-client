from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FeeBucket")


@_attrs_define
class FeeBucket:
    """
    Attributes:
        feerate (float | None | Unset):
        vsize (int | None | Unset):
    """

    feerate: float | None | Unset = UNSET
    vsize: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        feerate: float | None | Unset
        if isinstance(self.feerate, Unset):
            feerate = UNSET
        else:
            feerate = self.feerate

        vsize: int | None | Unset
        if isinstance(self.vsize, Unset):
            vsize = UNSET
        else:
            vsize = self.vsize

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if feerate is not UNSET:
            field_dict["feerate"] = feerate
        if vsize is not UNSET:
            field_dict["vsize"] = vsize

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_feerate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        feerate = _parse_feerate(d.pop("feerate", UNSET))

        def _parse_vsize(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vsize = _parse_vsize(d.pop("vsize", UNSET))

        fee_bucket = cls(
            feerate=feerate,
            vsize=vsize,
        )

        fee_bucket.additional_properties = d
        return fee_bucket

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
