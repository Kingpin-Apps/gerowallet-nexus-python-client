from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bulk_asset_metadata_response_dto_data import BulkAssetMetadataResponseDtoData


T = TypeVar("T", bound="BulkAssetMetadataResponseDto")


@_attrs_define
class BulkAssetMetadataResponseDto:
    """Asset metadata keyed by unit

    Attributes:
        data (BulkAssetMetadataResponseDtoData | Unset): Unit to its metadata. Every requested unit is present, in
            request order and in the caller's spelling; a unit that is unknown or has none of the three kinds of metadata
            maps to null. Example: {'9a2ec5c92daccbb269611a9eae7a40f9788d3f9c0229661b6234286f000de1406f766f3532':
            {'onchainMetadata': None, 'cip68Metadata': {'name': 'OVO 52', 'image':
            'ipfs://QmerWgPdvgPqS2KUo7jMKd2UUNt5D68iEmTJcTM4Ffv5XQ', 'mediaType': 'image/gif'}, 'cip68Version': 1,
            'metadata': None}}.
    """

    data: BulkAssetMetadataResponseDtoData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_asset_metadata_response_dto_data import BulkAssetMetadataResponseDtoData

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: BulkAssetMetadataResponseDtoData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = BulkAssetMetadataResponseDtoData.from_dict(_data)

        bulk_asset_metadata_response_dto = cls(
            data=data,
        )

        bulk_asset_metadata_response_dto.additional_properties = d
        return bulk_asset_metadata_response_dto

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
