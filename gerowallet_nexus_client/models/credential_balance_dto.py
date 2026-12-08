from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_balance_dto import AssetBalanceDto


T = TypeVar("T", bound="CredentialBalanceDto")


@_attrs_define
class CredentialBalanceDto:
    """Total holdings of one payment credential

    Attributes:
        credential (str | Unset): The payment credential, as requested Example:
            87be75696aea59b41b36415d0b7c8b7a0c21fe3dd5a63939acfbc3a0.
        lovelace (str | Unset): Total lovelace held. Zero when the credential holds nothing. Example: 4818659.
        assets (list[AssetBalanceDto] | Unset): Native assets held, one entry per unit, ordered by unit. Empty when the
            credential holds only ADA.
    """

    credential: str | Unset = UNSET
    lovelace: str | Unset = UNSET
    assets: list[AssetBalanceDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

        lovelace = self.lovelace

        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credential is not UNSET:
            field_dict["credential"] = credential
        if lovelace is not UNSET:
            field_dict["lovelace"] = lovelace
        if assets is not UNSET:
            field_dict["assets"] = assets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_balance_dto import AssetBalanceDto

        d = dict(src_dict)
        credential = d.pop("credential", UNSET)

        lovelace = d.pop("lovelace", UNSET)

        _assets = d.pop("assets", UNSET)
        assets: list[AssetBalanceDto] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = AssetBalanceDto.from_dict(assets_item_data)

                assets.append(assets_item)

        credential_balance_dto = cls(
            credential=credential,
            lovelace=lovelace,
            assets=assets,
        )

        credential_balance_dto.additional_properties = d
        return credential_balance_dto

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
