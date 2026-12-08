from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_asset_request import TxAssetRequest


T = TypeVar("T", bound="TxInputRequest")


@_attrs_define
class TxInputRequest:
    """
    Attributes:
        tx_hash (str):
        address (str):
        lovelace (str):
        output_index (int | Unset):
        assets (list[TxAssetRequest] | Unset):
        data_hash (str | Unset):
        inline_datum (str | Unset):
        reference_script_hash (str | Unset):
    """

    tx_hash: str
    address: str
    lovelace: str
    output_index: int | Unset = UNSET
    assets: list[TxAssetRequest] | Unset = UNSET
    data_hash: str | Unset = UNSET
    inline_datum: str | Unset = UNSET
    reference_script_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        address = self.address

        lovelace = self.lovelace

        output_index = self.output_index

        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

        data_hash = self.data_hash

        inline_datum = self.inline_datum

        reference_script_hash = self.reference_script_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txHash": tx_hash,
                "address": address,
                "lovelace": lovelace,
            }
        )
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if assets is not UNSET:
            field_dict["assets"] = assets
        if data_hash is not UNSET:
            field_dict["dataHash"] = data_hash
        if inline_datum is not UNSET:
            field_dict["inlineDatum"] = inline_datum
        if reference_script_hash is not UNSET:
            field_dict["referenceScriptHash"] = reference_script_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_asset_request import TxAssetRequest

        d = dict(src_dict)
        tx_hash = d.pop("txHash")

        address = d.pop("address")

        lovelace = d.pop("lovelace")

        output_index = d.pop("outputIndex", UNSET)

        _assets = d.pop("assets", UNSET)
        assets: list[TxAssetRequest] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = TxAssetRequest.from_dict(assets_item_data)

                assets.append(assets_item)

        data_hash = d.pop("dataHash", UNSET)

        inline_datum = d.pop("inlineDatum", UNSET)

        reference_script_hash = d.pop("referenceScriptHash", UNSET)

        tx_input_request = cls(
            tx_hash=tx_hash,
            address=address,
            lovelace=lovelace,
            output_index=output_index,
            assets=assets,
            data_hash=data_hash,
            inline_datum=inline_datum,
            reference_script_hash=reference_script_hash,
        )

        tx_input_request.additional_properties = d
        return tx_input_request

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
