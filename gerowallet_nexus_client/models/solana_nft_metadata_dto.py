from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        nfts (list[SolanaNftDto] | None | Unset): One entry per mint asked, in the order asked
    """

    nfts: list[SolanaNftDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nfts: list[dict[str, Any]] | None | Unset
        if isinstance(self.nfts, Unset):
            nfts = UNSET
        elif isinstance(self.nfts, list):
            nfts = []
            for nfts_type_0_item_data in self.nfts:
                nfts_type_0_item = nfts_type_0_item_data.to_dict()
                nfts.append(nfts_type_0_item)

        else:
            nfts = self.nfts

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

        def _parse_nfts(data: object) -> list[SolanaNftDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                nfts_type_0 = []
                _nfts_type_0 = data
                for nfts_type_0_item_data in _nfts_type_0:
                    nfts_type_0_item = SolanaNftDto.from_dict(nfts_type_0_item_data)

                    nfts_type_0.append(nfts_type_0_item)

                return nfts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SolanaNftDto] | None | Unset, data)

        nfts = _parse_nfts(d.pop("nfts", UNSET))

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
