from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_asset_request import TxAssetRequest


T = TypeVar("T", bound="TxOutputRequest")


@_attrs_define
class TxOutputRequest:
    """
    Attributes:
        address (str):
        lovelace (str):
        assets (list[TxAssetRequest] | Unset):
    """

    address: str
    lovelace: str
    assets: list[TxAssetRequest] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        lovelace = self.lovelace

        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "lovelace": lovelace,
            }
        )
        if assets is not UNSET:
            field_dict["assets"] = assets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_asset_request import TxAssetRequest

        d = dict(src_dict)
        address = d.pop("address")

        lovelace = d.pop("lovelace")

        _assets = d.pop("assets", UNSET)
        assets: list[TxAssetRequest] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = TxAssetRequest.from_dict(assets_item_data)

                assets.append(assets_item)

        tx_output_request = cls(
            address=address,
            lovelace=lovelace,
            assets=assets,
        )

        tx_output_request.additional_properties = d
        return tx_output_request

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
