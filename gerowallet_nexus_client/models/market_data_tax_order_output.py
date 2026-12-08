from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTaxOrderOutput")


@_attrs_define
class MarketDataTaxOrderOutput:
    """
    Attributes:
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        dex (None | str | Unset):
        status (None | str | Unset):
        block_time (int | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    dex: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    block_time: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if dex is not UNSET:
            field_dict["dex"] = dex
        if status is not UNSET:
            field_dict["status"] = status
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("outputIndex", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        market_data_tax_order_output = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            dex=dex,
            status=status,
            block_time=block_time,
        )

        market_data_tax_order_output.additional_properties = d
        return market_data_tax_order_output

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
