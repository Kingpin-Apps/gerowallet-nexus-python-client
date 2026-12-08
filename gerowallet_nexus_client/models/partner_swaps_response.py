from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        swaps (list[PartnerSwapEvent] | None | Unset):
        next_cursor (None | str | Unset): Opaque cursor for the next (older) page, or null on the last page.
    """

    swaps: list[PartnerSwapEvent] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        swaps: list[dict[str, Any]] | None | Unset
        if isinstance(self.swaps, Unset):
            swaps = UNSET
        elif isinstance(self.swaps, list):
            swaps = []
            for swaps_type_0_item_data in self.swaps:
                swaps_type_0_item = swaps_type_0_item_data.to_dict()
                swaps.append(swaps_type_0_item)

        else:
            swaps = self.swaps

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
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

        def _parse_swaps(data: object) -> list[PartnerSwapEvent] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                swaps_type_0 = []
                _swaps_type_0 = data
                for swaps_type_0_item_data in _swaps_type_0:
                    swaps_type_0_item = PartnerSwapEvent.from_dict(swaps_type_0_item_data)

                    swaps_type_0.append(swaps_type_0_item)

                return swaps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PartnerSwapEvent] | None | Unset, data)

        swaps = _parse_swaps(d.pop("swaps", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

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
