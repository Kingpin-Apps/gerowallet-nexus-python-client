from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_swap_window import PartnerSwapWindow


T = TypeVar("T", bound="PartnerSwapSummaryResponse")


@_attrs_define
class PartnerSwapSummaryResponse:
    """Swap counts and ADA volume for the authenticated key over the last 24 hours, 7 days and 30 days.

    Attributes:
        as_of (datetime.datetime | Unset): When the figures were computed. Every window ends here.
        last24h (PartnerSwapWindow | Unset): Swap counts and ADA volume over one window, bucketed by build time.
        last7d (PartnerSwapWindow | Unset): Swap counts and ADA volume over one window, bucketed by build time.
        last30d (PartnerSwapWindow | Unset): Swap counts and ADA volume over one window, bucketed by build time.
    """

    as_of: datetime.datetime | Unset = UNSET
    last24h: PartnerSwapWindow | Unset = UNSET
    last7d: PartnerSwapWindow | Unset = UNSET
    last30d: PartnerSwapWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        as_of: str | Unset = UNSET
        if not isinstance(self.as_of, Unset):
            as_of = self.as_of.isoformat()

        last24h: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last24h, Unset):
            last24h = self.last24h.to_dict()

        last7d: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last7d, Unset):
            last7d = self.last7d.to_dict()

        last30d: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last30d, Unset):
            last30d = self.last30d.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if last24h is not UNSET:
            field_dict["last24h"] = last24h
        if last7d is not UNSET:
            field_dict["last7d"] = last7d
        if last30d is not UNSET:
            field_dict["last30d"] = last30d

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_swap_window import PartnerSwapWindow

        d = dict(src_dict)
        _as_of = d.pop("asOf", UNSET)
        as_of: datetime.datetime | Unset
        if isinstance(_as_of, Unset):
            as_of = UNSET
        else:
            as_of = datetime.datetime.fromisoformat(_as_of)

        _last24h = d.pop("last24h", UNSET)
        last24h: PartnerSwapWindow | Unset
        if isinstance(_last24h, Unset):
            last24h = UNSET
        else:
            last24h = PartnerSwapWindow.from_dict(_last24h)

        _last7d = d.pop("last7d", UNSET)
        last7d: PartnerSwapWindow | Unset
        if isinstance(_last7d, Unset):
            last7d = UNSET
        else:
            last7d = PartnerSwapWindow.from_dict(_last7d)

        _last30d = d.pop("last30d", UNSET)
        last30d: PartnerSwapWindow | Unset
        if isinstance(_last30d, Unset):
            last30d = UNSET
        else:
            last30d = PartnerSwapWindow.from_dict(_last30d)

        partner_swap_summary_response = cls(
            as_of=as_of,
            last24h=last24h,
            last7d=last7d,
            last30d=last30d,
        )

        partner_swap_summary_response.additional_properties = d
        return partner_swap_summary_response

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
