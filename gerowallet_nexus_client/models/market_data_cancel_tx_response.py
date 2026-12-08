from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataCancelTxResponse")


@_attrs_define
class MarketDataCancelTxResponse:
    """
    Attributes:
        unsigned_tx_cbor (None | str | Unset):
        tx_body_hash (None | str | Unset):
    """

    unsigned_tx_cbor: None | str | Unset = UNSET
    tx_body_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unsigned_tx_cbor: None | str | Unset
        if isinstance(self.unsigned_tx_cbor, Unset):
            unsigned_tx_cbor = UNSET
        else:
            unsigned_tx_cbor = self.unsigned_tx_cbor

        tx_body_hash: None | str | Unset
        if isinstance(self.tx_body_hash, Unset):
            tx_body_hash = UNSET
        else:
            tx_body_hash = self.tx_body_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unsigned_tx_cbor is not UNSET:
            field_dict["unsignedTxCbor"] = unsigned_tx_cbor
        if tx_body_hash is not UNSET:
            field_dict["txBodyHash"] = tx_body_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_unsigned_tx_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unsigned_tx_cbor = _parse_unsigned_tx_cbor(d.pop("unsignedTxCbor", UNSET))

        def _parse_tx_body_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_body_hash = _parse_tx_body_hash(d.pop("txBodyHash", UNSET))

        market_data_cancel_tx_response = cls(
            unsigned_tx_cbor=unsigned_tx_cbor,
            tx_body_hash=tx_body_hash,
        )

        market_data_cancel_tx_response.additional_properties = d
        return market_data_cancel_tx_response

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
