from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConstitutionDto")


@_attrs_define
class ConstitutionDto:
    """
    Attributes:
        active_epoch (int | None | Unset):
        anchor_url (None | str | Unset):
        anchor_hash (None | str | Unset):
        script (None | str | Unset):
    """

    active_epoch: int | None | Unset = UNSET
    anchor_url: None | str | Unset = UNSET
    anchor_hash: None | str | Unset = UNSET
    script: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_epoch: int | None | Unset
        if isinstance(self.active_epoch, Unset):
            active_epoch = UNSET
        else:
            active_epoch = self.active_epoch

        anchor_url: None | str | Unset
        if isinstance(self.anchor_url, Unset):
            anchor_url = UNSET
        else:
            anchor_url = self.anchor_url

        anchor_hash: None | str | Unset
        if isinstance(self.anchor_hash, Unset):
            anchor_hash = UNSET
        else:
            anchor_hash = self.anchor_hash

        script: None | str | Unset
        if isinstance(self.script, Unset):
            script = UNSET
        else:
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

        def _parse_active_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        active_epoch = _parse_active_epoch(d.pop("activeEpoch", UNSET))

        def _parse_anchor_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anchor_url = _parse_anchor_url(d.pop("anchorUrl", UNSET))

        def _parse_anchor_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anchor_hash = _parse_anchor_hash(d.pop("anchorHash", UNSET))

        def _parse_script(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script = _parse_script(d.pop("script", UNSET))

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
