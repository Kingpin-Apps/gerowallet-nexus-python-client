from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSubmitTxRequest")


@_attrs_define
class MarketDataSubmitTxRequest:
    """
    Attributes:
        unsigned_tx_cbor (None | str | Unset):
        user_witness_hex (None | str | Unset):
    """

    unsigned_tx_cbor: None | str | Unset = UNSET
    user_witness_hex: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unsigned_tx_cbor: None | str | Unset
        if isinstance(self.unsigned_tx_cbor, Unset):
            unsigned_tx_cbor = UNSET
        else:
            unsigned_tx_cbor = self.unsigned_tx_cbor

        user_witness_hex: None | str | Unset
        if isinstance(self.user_witness_hex, Unset):
            user_witness_hex = UNSET
        else:
            user_witness_hex = self.user_witness_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unsigned_tx_cbor is not UNSET:
            field_dict["unsignedTxCbor"] = unsigned_tx_cbor
        if user_witness_hex is not UNSET:
            field_dict["userWitnessHex"] = user_witness_hex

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

        def _parse_user_witness_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_witness_hex = _parse_user_witness_hex(d.pop("userWitnessHex", UNSET))

        market_data_submit_tx_request = cls(
            unsigned_tx_cbor=unsigned_tx_cbor,
            user_witness_hex=user_witness_hex,
        )

        market_data_submit_tx_request.additional_properties = d
        return market_data_submit_tx_request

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
