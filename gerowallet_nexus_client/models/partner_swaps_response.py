from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_swap_event import PartnerSwapEvent


T = TypeVar("T", bound="PartnerSwapsResponse")


@_attrs_define
class PartnerSwapsResponse:
    """A page of your swaps, newest first.

    Attributes:
        swaps (list[PartnerSwapEvent] | Unset):
        next_cursor (str | Unset): Opaque cursor for the next (older) page, or null on the last page.
    """

    swaps: list[PartnerSwapEvent] | Unset = UNSET
    next_cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        swaps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.swaps, Unset):
            swaps = []
            for swaps_item_data in self.swaps:
                swaps_item = swaps_item_data.to_dict()
                swaps.append(swaps_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if swaps is not UNSET:
            field_dict["swaps"] = swaps
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_swap_event import PartnerSwapEvent

        d = dict(src_dict)
        _swaps = d.pop("swaps", UNSET)
        swaps: list[PartnerSwapEvent] | Unset = UNSET
        if _swaps is not UNSET:
            swaps = []
            for swaps_item_data in _swaps:
                swaps_item = PartnerSwapEvent.from_dict(swaps_item_data)

                swaps.append(swaps_item)

        next_cursor = d.pop("nextCursor", UNSET)

        partner_swaps_response = cls(
            swaps=swaps,
            next_cursor=next_cursor,
        )

        partner_swaps_response.additional_properties = d
        return partner_swaps_response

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
