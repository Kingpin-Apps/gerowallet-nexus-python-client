from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_metadata_dto import AssetMetadataDto


T = TypeVar("T", bound="AssetMetadataEntryDto")


@_attrs_define
class AssetMetadataEntryDto:
    """CIP-25, CIP-68 and token-registry metadata of one asset

    Attributes:
        onchain_metadata (str | Unset): The asset's own CIP-25 entry from label 721 of its minting transaction: only
            this asset's object, not the whole label-721 body. Null when the minting transaction carries no entry for the
            asset. Example: {'name': 'OVO 52', 'image': 'ipfs://QmerWgPdvgPqS2KUo7jMKd2UUNt5D68iEmTJcTM4Ffv5XQ'}.
        cip_68_metadata (str | Unset): The CIP-68 reference datum's metadata map decoded to JSON. Byte strings are UTF-8
            text where they are valid UTF-8 with no control characters, otherwise hex. Chunked lists (strings split into
            64-byte pieces) are kept as arrays. Null when the asset has no reference datum. Example: {'name': 'OVO 52',
            'image': 'ipfs://QmerWgPdvgPqS2KUo7jMKd2UUNt5D68iEmTJcTM4Ffv5XQ', 'mediaType': 'image/gif'}.
        cip_68_version (int | Unset): The CIP-68 reference datum's version field. Null when there is no reference datum
            or it carries no integer version. Example: 1.
        metadata (AssetMetadataDto | Unset):
    """

    onchain_metadata: str | Unset = UNSET
    cip_68_metadata: str | Unset = UNSET
    cip_68_version: int | Unset = UNSET
    metadata: AssetMetadataDto | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        onchain_metadata = self.onchain_metadata

        cip_68_metadata = self.cip_68_metadata

        cip_68_version = self.cip_68_version

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if onchain_metadata is not UNSET:
            field_dict["onchainMetadata"] = onchain_metadata
        if cip_68_metadata is not UNSET:
            field_dict["cip68Metadata"] = cip_68_metadata
        if cip_68_version is not UNSET:
            field_dict["cip68Version"] = cip_68_version
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_metadata_dto import AssetMetadataDto

        d = dict(src_dict)
        onchain_metadata = d.pop("onchainMetadata", UNSET)

        cip_68_metadata = d.pop("cip68Metadata", UNSET)

        cip_68_version = d.pop("cip68Version", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: AssetMetadataDto | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = AssetMetadataDto.from_dict(_metadata)

        asset_metadata_entry_dto = cls(
            onchain_metadata=onchain_metadata,
            cip_68_metadata=cip_68_metadata,
            cip_68_version=cip_68_version,
            metadata=metadata,
        )

        asset_metadata_entry_dto.additional_properties = d
        return asset_metadata_entry_dto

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
