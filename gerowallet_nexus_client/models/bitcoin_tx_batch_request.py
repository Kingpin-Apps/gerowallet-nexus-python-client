from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinTxBatchRequest")


@_attrs_define
class BitcoinTxBatchRequest:
    """Batch transaction lookup request

    Attributes:
        txids (list[str]): Transaction ids, max 250 per call
        include_hex (bool | None | Unset): Include raw hex per transaction (default false)
    """

    txids: list[str]
    include_hex: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txids = self.txids

        include_hex: bool | None | Unset
        if isinstance(self.include_hex, Unset):
            include_hex = UNSET
        else:
            include_hex = self.include_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txids": txids,
            }
        )
        if include_hex is not UNSET:
            field_dict["includeHex"] = include_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        txids = cast(list[str], d.pop("txids"))

        def _parse_include_hex(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_hex = _parse_include_hex(d.pop("includeHex", UNSET))

        bitcoin_tx_batch_request = cls(
            txids=txids,
            include_hex=include_hex,
        )

        bitcoin_tx_batch_request.additional_properties = d
        return bitcoin_tx_batch_request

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
