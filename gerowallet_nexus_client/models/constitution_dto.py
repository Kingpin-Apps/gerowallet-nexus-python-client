from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConstitutionDto")


@_attrs_define
class ConstitutionDto:
    """
    Attributes:
        active_epoch (int | Unset):
        anchor_url (str | Unset):
        anchor_hash (str | Unset):
        script (str | Unset):
    """

    active_epoch: int | Unset = UNSET
    anchor_url: str | Unset = UNSET
    anchor_hash: str | Unset = UNSET
    script: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_epoch = self.active_epoch

        anchor_url = self.anchor_url

        anchor_hash = self.anchor_hash

        script = self.script

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_epoch is not UNSET:
            field_dict["activeEpoch"] = active_epoch
        if anchor_url is not UNSET:
            field_dict["anchorUrl"] = anchor_url
        if anchor_hash is not UNSET:
            field_dict["anchorHash"] = anchor_hash
        if script is not UNSET:
            field_dict["script"] = script

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active_epoch = d.pop("activeEpoch", UNSET)

        anchor_url = d.pop("anchorUrl", UNSET)

        anchor_hash = d.pop("anchorHash", UNSET)

        script = d.pop("script", UNSET)

        constitution_dto = cls(
            active_epoch=active_epoch,
            anchor_url=anchor_url,
            anchor_hash=anchor_hash,
            script=script,
        )

        constitution_dto.additional_properties = d
        return constitution_dto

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
