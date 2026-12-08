from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerSwapWindow")


@_attrs_define
class PartnerSwapWindow:
    """Swap counts and ADA volume over one window, bucketed by build time.

    Attributes:
        window (str | Unset): 24h, 7d or 30d. Example: 24h.
        from_ (datetime.datetime | Unset): Inclusive start of the window. Rolling for 24h; midnight UTC for 7d and 30d.
        to (datetime.datetime | Unset): When the figures were computed.
        builds (int | Unset): Swap transactions built in the window. Example: 42.
        submitted (int | Unset): Of those, the ones the wallet submitted (a transaction hash exists). Example: 37.
        confirmed (int | Unset): Of those, the ones that confirmed on chain. Example: 35.
        volume_ada (float | Unset): ADA notional of the confirmed swaps that carry one, in ADA. Example: 12500.5.
        volume_orders (int | Unset): How many confirmed swaps carried a notional; below confirmed means partial
            coverage. Example: 35.
    """

    window: str | Unset = UNSET
    from_: datetime.datetime | Unset = UNSET
    to: datetime.datetime | Unset = UNSET
    builds: int | Unset = UNSET
    submitted: int | Unset = UNSET
    confirmed: int | Unset = UNSET
    volume_ada: float | Unset = UNSET
    volume_orders: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        builds = self.builds

        submitted = self.submitted

        confirmed = self.confirmed

        volume_ada = self.volume_ada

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
        window = d.pop("window", UNSET)

        _from_ = d.pop("from", UNSET)
        from_: datetime.datetime | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = datetime.datetime.fromisoformat(_from_)

        _to = d.pop("to", UNSET)
        to: datetime.datetime | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = datetime.datetime.fromisoformat(_to)

        builds = d.pop("builds", UNSET)

        submitted = d.pop("submitted", UNSET)

        confirmed = d.pop("confirmed", UNSET)

        volume_ada = d.pop("volumeAda", UNSET)

        volume_orders = d.pop("volumeOrders", UNSET)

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
