from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        output_index (int | None | Unset):
        assets (list[TxAssetRequest] | None | Unset):
        data_hash (None | str | Unset):
        inline_datum (None | str | Unset):
        reference_script_hash (None | str | Unset):
    """

    tx_hash: str
    address: str
    lovelace: str
    output_index: int | None | Unset = UNSET
    assets: list[TxAssetRequest] | None | Unset = UNSET
    data_hash: None | str | Unset = UNSET
    inline_datum: None | str | Unset = UNSET
    reference_script_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        address = self.address

        lovelace = self.lovelace

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets, Unset):
            assets = UNSET
        elif isinstance(self.assets, list):
            assets = []
            for assets_type_0_item_data in self.assets:
                assets_type_0_item = assets_type_0_item_data.to_dict()
                assets.append(assets_type_0_item)

        else:
            assets = self.assets

        data_hash: None | str | Unset
        if isinstance(self.data_hash, Unset):
            data_hash = UNSET
        else:
            data_hash = self.data_hash

        inline_datum: None | str | Unset
        if isinstance(self.inline_datum, Unset):
            inline_datum = UNSET
        else:
            inline_datum = self.inline_datum

        reference_script_hash: None | str | Unset
        if isinstance(self.reference_script_hash, Unset):
            reference_script_hash = UNSET
        else:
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

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("outputIndex", UNSET))

        def _parse_assets(data: object) -> list[TxAssetRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_type_0 = []
                _assets_type_0 = data
                for assets_type_0_item_data in _assets_type_0:
                    assets_type_0_item = TxAssetRequest.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxAssetRequest] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        def _parse_data_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_hash = _parse_data_hash(d.pop("dataHash", UNSET))

        def _parse_inline_datum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inline_datum = _parse_inline_datum(d.pop("inlineDatum", UNSET))

        def _parse_reference_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_script_hash = _parse_reference_script_hash(d.pop("referenceScriptHash", UNSET))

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
