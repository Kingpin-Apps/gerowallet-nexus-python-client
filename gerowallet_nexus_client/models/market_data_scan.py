from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_scan_mode import MarketDataScanMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataScan")


@_attrs_define
class MarketDataScan:
    """How the page was read.

    Attributes:
        mode (MarketDataScanMode | Unset): FULL: cut from the wallet's whole list; a page has fewer than limit rows only
            when it is the last. WINDOWED: the wallet has a very large history, so each page reads only the next stretch of
            it; a page can hold fewer than limit rows, even none, and still carry nextCursor. Keep paging until nextCursor
            is null. Example: WINDOWED.
        partial (bool | Unset): True when this page holds fewer than limit rows and nextCursor is set: more may follow.
            A client shows a loading row and requests nextCursor. Always false for FULL.
        scanned_to (int | Unset): WINDOWED only: block time (unix seconds) the scan reached, in the requested order. A
            client can show "searched back to" this date. Null for FULL.
    """

    mode: MarketDataScanMode | Unset = UNSET
    partial: bool | Unset = UNSET
    scanned_to: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        partial = self.partial

        scanned_to = self.scanned_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if partial is not UNSET:
            field_dict["partial"] = partial
        if scanned_to is not UNSET:
            field_dict["scannedTo"] = scanned_to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: MarketDataScanMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = MarketDataScanMode(_mode)

        partial = d.pop("partial", UNSET)

        scanned_to = d.pop("scannedTo", UNSET)

        market_data_scan = cls(
            mode=mode,
            partial=partial,
            scanned_to=scanned_to,
        )

        market_data_scan.additional_properties = d
        return market_data_scan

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
