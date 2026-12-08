from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerSwapWindow")


@_attrs_define
class PartnerSwapWindow:
    """Swap counts and ADA volume over one window, bucketed by build time.

    Attributes:
        window (None | str | Unset): 24h, 7d or 30d. Example: 24h.
        from_ (datetime.datetime | None | Unset): Inclusive start of the window. Rolling for 24h; midnight UTC for 7d
            and 30d.
        to (datetime.datetime | None | Unset): When the figures were computed.
        builds (int | None | Unset): Swap transactions built in the window. Example: 42.
        submitted (int | None | Unset): Of those, the ones the wallet submitted (a transaction hash exists). Example:
            37.
        confirmed (int | None | Unset): Of those, the ones that confirmed on chain. Example: 35.
        volume_ada (float | None | Unset): ADA notional of the confirmed swaps that carry one, in ADA. Example: 12500.5.
        volume_orders (int | None | Unset): How many confirmed swaps carried a notional; below confirmed means partial
            coverage. Example: 35.
    """

    window: None | str | Unset = UNSET
    from_: datetime.datetime | None | Unset = UNSET
    to: datetime.datetime | None | Unset = UNSET
    builds: int | None | Unset = UNSET
    submitted: int | None | Unset = UNSET
    confirmed: int | None | Unset = UNSET
    volume_ada: float | None | Unset = UNSET
    volume_orders: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window: None | str | Unset
        if isinstance(self.window, Unset):
            window = UNSET
        else:
            window = self.window

        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        elif isinstance(self.from_, datetime.datetime):
            from_ = self.from_.isoformat()
        else:
            from_ = self.from_

        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        elif isinstance(self.to, datetime.datetime):
            to = self.to.isoformat()
        else:
            to = self.to

        builds: int | None | Unset
        if isinstance(self.builds, Unset):
            builds = UNSET
        else:
            builds = self.builds

        submitted: int | None | Unset
        if isinstance(self.submitted, Unset):
            submitted = UNSET
        else:
            submitted = self.submitted

        confirmed: int | None | Unset
        if isinstance(self.confirmed, Unset):
            confirmed = UNSET
        else:
            confirmed = self.confirmed

        volume_ada: float | None | Unset
        if isinstance(self.volume_ada, Unset):
            volume_ada = UNSET
        else:
            volume_ada = self.volume_ada

        volume_orders: int | None | Unset
        if isinstance(self.volume_orders, Unset):
            volume_orders = UNSET
        else:
            volume_orders = self.volume_orders

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if window is not UNSET:
            field_dict["window"] = window
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if builds is not UNSET:
            field_dict["builds"] = builds
        if submitted is not UNSET:
            field_dict["submitted"] = submitted
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if volume_ada is not UNSET:
            field_dict["volumeAda"] = volume_ada
        if volume_orders is not UNSET:
            field_dict["volumeOrders"] = volume_orders

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_window(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        window = _parse_window(d.pop("window", UNSET))

        def _parse_from_(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_0 = datetime.datetime.fromisoformat(data)

                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))

        def _parse_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                to_type_0 = datetime.datetime.fromisoformat(data)

                return to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        to = _parse_to(d.pop("to", UNSET))

        def _parse_builds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        builds = _parse_builds(d.pop("builds", UNSET))

        def _parse_submitted(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        submitted = _parse_submitted(d.pop("submitted", UNSET))

        def _parse_confirmed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        confirmed = _parse_confirmed(d.pop("confirmed", UNSET))

        def _parse_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_ada = _parse_volume_ada(d.pop("volumeAda", UNSET))

        def _parse_volume_orders(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        volume_orders = _parse_volume_orders(d.pop("volumeOrders", UNSET))

        partner_swap_window = cls(
            window=window,
            from_=from_,
            to=to,
            builds=builds,
            submitted=submitted,
            confirmed=confirmed,
            volume_ada=volume_ada,
            volume_orders=volume_orders,
        )

        partner_swap_window.additional_properties = d
        return partner_swap_window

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
