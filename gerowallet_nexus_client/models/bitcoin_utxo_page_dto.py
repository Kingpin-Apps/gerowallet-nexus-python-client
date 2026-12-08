from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bitcoin_indexer_tip_dto import BitcoinIndexerTipDto
    from ..models.bitcoin_utxo_dto import BitcoinUtxoDto


T = TypeVar("T", bound="BitcoinUtxoPageDto")


@_attrs_define
class BitcoinUtxoPageDto:
    """Paged UTXO listing, returned by /utxos/page. The unpaged /utxos endpoint returns the bare array instead.

    Attributes:
        data (list[BitcoinUtxoDto] | Unset): UTXOs: confirmed ascending by (blockHeight, txid, vout), then unconfirmed
            (status.confirmed=false) by (txid, vout)
        tip (BitcoinIndexerTipDto | Unset): Chain tip as seen by the address indexer (electrs) that served the same
            response. Store blockHeight as the next scan watermark; it is fetched before the data query, so it is never
            ahead of the returned data.
        next_cursor (str | Unset): Opaque cursor for the next page; absent when exhausted
    """

    data: list[BitcoinUtxoDto] | Unset = UNSET
    tip: BitcoinIndexerTipDto | Unset = UNSET
    next_cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        tip: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tip, Unset):
            tip = self.tip.to_dict()

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if tip is not UNSET:
            field_dict["tip"] = tip
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bitcoin_indexer_tip_dto import BitcoinIndexerTipDto
        from ..models.bitcoin_utxo_dto import BitcoinUtxoDto

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[BitcoinUtxoDto] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = BitcoinUtxoDto.from_dict(data_item_data)

                data.append(data_item)

        _tip = d.pop("tip", UNSET)
        tip: BitcoinIndexerTipDto | Unset
        if isinstance(_tip, Unset):
            tip = UNSET
        else:
            tip = BitcoinIndexerTipDto.from_dict(_tip)

        next_cursor = d.pop("nextCursor", UNSET)

        bitcoin_utxo_page_dto = cls(
            data=data,
            tip=tip,
            next_cursor=next_cursor,
        )

        bitcoin_utxo_page_dto.additional_properties = d
        return bitcoin_utxo_page_dto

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
