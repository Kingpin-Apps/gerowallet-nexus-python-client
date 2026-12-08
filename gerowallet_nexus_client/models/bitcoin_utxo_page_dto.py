from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        data (list[BitcoinUtxoDto] | None | Unset): UTXOs: confirmed ascending by (blockHeight, txid, vout), then
            unconfirmed (status.confirmed=false) by (txid, vout)
        tip (BitcoinIndexerTipDto | None | Unset): Indexer tip the response was computed against; safe watermark
        next_cursor (None | str | Unset): Opaque cursor for the next page; absent when exhausted
    """

    data: list[BitcoinUtxoDto] | None | Unset = UNSET
    tip: BitcoinIndexerTipDto | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.bitcoin_indexer_tip_dto import BitcoinIndexerTipDto

        data: list[dict[str, Any]] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, list):
            data = []
            for data_type_0_item_data in self.data:
                data_type_0_item = data_type_0_item_data.to_dict()
                data.append(data_type_0_item)

        else:
            data = self.data

        tip: dict[str, Any] | None | Unset
        if isinstance(self.tip, Unset):
            tip = UNSET
        elif isinstance(self.tip, BitcoinIndexerTipDto):
            tip = self.tip.to_dict()
        else:
            tip = self.tip

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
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

        def _parse_data(data: object) -> list[BitcoinUtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_type_0 = []
                _data_type_0 = data
                for data_type_0_item_data in _data_type_0:
                    data_type_0_item = BitcoinUtxoDto.from_dict(data_type_0_item_data)

                    data_type_0.append(data_type_0_item)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BitcoinUtxoDto] | None | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        def _parse_tip(data: object) -> BitcoinIndexerTipDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tip_type_0 = BitcoinIndexerTipDto.from_dict(data)

                return tip_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BitcoinIndexerTipDto | None | Unset, data)

        tip = _parse_tip(d.pop("tip", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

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
