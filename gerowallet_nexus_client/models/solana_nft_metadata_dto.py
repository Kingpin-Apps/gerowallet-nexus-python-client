from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_nft_dto import SolanaNftDto


T = TypeVar("T", bound="SolanaNftMetadataDto")


@_attrs_define
class SolanaNftMetadataDto:
    """
    Attributes:
        nfts (list[SolanaNftDto] | Unset): One entry per mint asked, in the order asked
    """

    nfts: list[SolanaNftDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nfts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nfts, Unset):
            nfts = []
            for nfts_item_data in self.nfts:
                nfts_item = nfts_item_data.to_dict()
                nfts.append(nfts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nfts is not UNSET:
            field_dict["nfts"] = nfts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_nft_dto import SolanaNftDto

        d = dict(src_dict)
        _nfts = d.pop("nfts", UNSET)
        nfts: list[SolanaNftDto] | Unset = UNSET
        if _nfts is not UNSET:
            nfts = []
            for nfts_item_data in _nfts:
                nfts_item = SolanaNftDto.from_dict(nfts_item_data)

                nfts.append(nfts_item)

        solana_nft_metadata_dto = cls(
            nfts=nfts,
        )

        solana_nft_metadata_dto.additional_properties = d
        return solana_nft_metadata_dto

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
