from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_event_dto import TaxEventDto
    from ..models.tax_events_response_coverage import TaxEventsResponseCoverage
    from ..models.tax_events_response_window import TaxEventsResponseWindow


T = TypeVar("T", bound="TaxEventsResponse")


@_attrs_define
class TaxEventsResponse:
    """One page of tax events.

    Attributes:
        events (list[TaxEventDto] | Unset): Events in chain order
        next_cursor (None | str | Unset): Pass as cursor to read the next page; null on the last page
        currency (str | Unset): The currency of every valueFiat (ISO 4217) Example: EUR.
        window (TaxEventsResponseWindow | Unset): {from, toExclusive, timezone}: the range this read covers; it can end
            earlier than asked, where the chain is settled
        coverage (TaxEventsResponseCoverage | Unset): {counts, excludes}: counts by coverage code over this page's
            events, and what is never classified
        classifier_version (int | Unset): The classification rules version Example: 4.
        computed_at (datetime.datetime | Unset): When this page was built
    """

    events: list[TaxEventDto] | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    currency: str | Unset = UNSET
    window: TaxEventsResponseWindow | Unset = UNSET
    coverage: TaxEventsResponseCoverage | Unset = UNSET
    classifier_version: int | Unset = UNSET
    computed_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        currency = self.currency

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

        coverage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coverage, Unset):
            coverage = self.coverage.to_dict()

        classifier_version = self.classifier_version

        computed_at: str | Unset = UNSET
        if not isinstance(self.computed_at, Unset):
            computed_at = self.computed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if events is not UNSET:
            field_dict["events"] = events
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if currency is not UNSET:
            field_dict["currency"] = currency
        if window is not UNSET:
            field_dict["window"] = window
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if classifier_version is not UNSET:
            field_dict["classifierVersion"] = classifier_version
        if computed_at is not UNSET:
            field_dict["computedAt"] = computed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tax_event_dto import TaxEventDto
        from ..models.tax_events_response_coverage import TaxEventsResponseCoverage
        from ..models.tax_events_response_window import TaxEventsResponseWindow

        d = dict(src_dict)
        _events = d.pop("events", UNSET)
        events: list[TaxEventDto] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = TaxEventDto.from_dict(events_item_data)

                events.append(events_item)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        currency = d.pop("currency", UNSET)

        _window = d.pop("window", UNSET)
        window: TaxEventsResponseWindow | Unset
        if isinstance(_window, Unset):
            window = UNSET
        else:
            window = TaxEventsResponseWindow.from_dict(_window)

        _coverage = d.pop("coverage", UNSET)
        coverage: TaxEventsResponseCoverage | Unset
        if isinstance(_coverage, Unset):
            coverage = UNSET
        else:
            coverage = TaxEventsResponseCoverage.from_dict(_coverage)

        classifier_version = d.pop("classifierVersion", UNSET)

        _computed_at = d.pop("computedAt", UNSET)
        computed_at: datetime.datetime | Unset
        if isinstance(_computed_at, Unset):
            computed_at = UNSET
        else:
            computed_at = datetime.datetime.fromisoformat(_computed_at)

        tax_events_response = cls(
            events=events,
            next_cursor=next_cursor,
            currency=currency,
            window=window,
            coverage=coverage,
            classifier_version=classifier_version,
            computed_at=computed_at,
        )

        tax_events_response.additional_properties = d
        return tax_events_response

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
