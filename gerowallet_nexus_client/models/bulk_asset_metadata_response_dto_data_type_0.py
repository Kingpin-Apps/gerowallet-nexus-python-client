from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.asset_metadata_entry_dto import AssetMetadataEntryDto


T = TypeVar("T", bound="BulkAssetMetadataResponseDtoDataType0")


@_attrs_define
class BulkAssetMetadataResponseDtoDataType0:
    """Unit to its metadata. Every requested unit is present, in request order and in the caller's spelling; a unit that is
    unknown or has none of the three kinds of metadata maps to null.

        Example:
            {'9a2ec5c92daccbb269611a9eae7a40f9788d3f9c0229661b6234286f000de1406f766f3532': {'onchainMetadata': None,
                'cip68Metadata': {'name': 'OVO 52', 'image': 'ipfs://QmerWgPdvgPqS2KUo7jMKd2UUNt5D68iEmTJcTM4Ffv5XQ',
                'mediaType': 'image/gif'}, 'cip68Version': 1, 'metadata': None}}

    """

    additional_properties: dict[str, AssetMetadataEntryDto] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_metadata_entry_dto import AssetMetadataEntryDto

        d = dict(src_dict)
        bulk_asset_metadata_response_dto_data_type_0 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = AssetMetadataEntryDto.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        bulk_asset_metadata_response_dto_data_type_0.additional_properties = additional_properties
        return bulk_asset_metadata_response_dto_data_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> AssetMetadataEntryDto:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: AssetMetadataEntryDto) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
