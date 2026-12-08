from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        as_of (datetime.datetime | None | Unset): When the figures were computed. Every window ends here.
        last24h (None | PartnerSwapWindow | Unset):
        last7d (None | PartnerSwapWindow | Unset):
        last30d (None | PartnerSwapWindow | Unset):
    """

    as_of: datetime.datetime | None | Unset = UNSET
    last24h: None | PartnerSwapWindow | Unset = UNSET
    last7d: None | PartnerSwapWindow | Unset = UNSET
    last30d: None | PartnerSwapWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_swap_window import PartnerSwapWindow

        as_of: None | str | Unset
        if isinstance(self.as_of, Unset):
            as_of = UNSET
        elif isinstance(self.as_of, datetime.datetime):
            as_of = self.as_of.isoformat()
        else:
            as_of = self.as_of

        last24h: dict[str, Any] | None | Unset
        if isinstance(self.last24h, Unset):
            last24h = UNSET
        elif isinstance(self.last24h, PartnerSwapWindow):
            last24h = self.last24h.to_dict()
        else:
            last24h = self.last24h

        last7d: dict[str, Any] | None | Unset
        if isinstance(self.last7d, Unset):
            last7d = UNSET
        elif isinstance(self.last7d, PartnerSwapWindow):
            last7d = self.last7d.to_dict()
        else:
            last7d = self.last7d

        last30d: dict[str, Any] | None | Unset
        if isinstance(self.last30d, Unset):
            last30d = UNSET
        elif isinstance(self.last30d, PartnerSwapWindow):
            last30d = self.last30d.to_dict()
        else:
            last30d = self.last30d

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

        def _parse_as_of(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                as_of_type_0 = datetime.datetime.fromisoformat(data)

                return as_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        as_of = _parse_as_of(d.pop("asOf", UNSET))

        def _parse_last24h(data: object) -> None | PartnerSwapWindow | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last24h_type_0 = PartnerSwapWindow.from_dict(data)

                return last24h_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSwapWindow | Unset, data)

        last24h = _parse_last24h(d.pop("last24h", UNSET))

        def _parse_last7d(data: object) -> None | PartnerSwapWindow | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last7d_type_0 = PartnerSwapWindow.from_dict(data)

                return last7d_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSwapWindow | Unset, data)

        last7d = _parse_last7d(d.pop("last7d", UNSET))

        def _parse_last30d(data: object) -> None | PartnerSwapWindow | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last30d_type_0 = PartnerSwapWindow.from_dict(data)

                return last30d_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSwapWindow | Unset, data)

        last30d = _parse_last30d(d.pop("last30d", UNSET))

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
