from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_asset_dto import SolanaAssetDto


T = TypeVar("T", bound="SolanaAssetsDto")


@_attrs_define
class SolanaAssetsDto:
    """
    Attributes:
        assets (list[SolanaAssetDto] | Unset): The owner's compressed NFTs and Metaplex Core assets (burnt ones left
            out)
        truncated (bool | Unset): True when the owner holds more than Nexus returns in one answer
    """

    assets: list[SolanaAssetDto] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if assets is not UNSET:
            field_dict["assets"] = assets
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_asset_dto import SolanaAssetDto

        d = dict(src_dict)
        _assets = d.pop("assets", UNSET)
        assets: list[SolanaAssetDto] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = SolanaAssetDto.from_dict(assets_item_data)

                assets.append(assets_item)

        truncated = d.pop("truncated", UNSET)

        solana_assets_dto = cls(
            assets=assets,
            truncated=truncated,
        )

        solana_assets_dto.additional_properties = d
        return solana_assets_dto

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
