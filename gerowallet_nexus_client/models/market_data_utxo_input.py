from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataUtxoInput")


@_attrs_define
class MarketDataUtxoInput:
    """
    Attributes:
        tx_hash (str | Unset):
        index (int | Unset):
        cbor_hex (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    index: int | Unset = UNSET
    cbor_hex: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        index = self.index

        cbor_hex = self.cbor_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if index is not UNSET:
            field_dict["index"] = index
        if cbor_hex is not UNSET:
            field_dict["cborHex"] = cbor_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        index = d.pop("index", UNSET)

        cbor_hex = d.pop("cborHex", UNSET)

        market_data_utxo_input = cls(
            tx_hash=tx_hash,
            index=index,
            cbor_hex=cbor_hex,
        )

        market_data_utxo_input.additional_properties = d
        return market_data_utxo_input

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
