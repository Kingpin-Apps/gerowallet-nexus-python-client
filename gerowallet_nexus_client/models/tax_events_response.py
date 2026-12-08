from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_event_dto import TaxEventDto
    from ..models.tax_events_response_coverage_type_0 import TaxEventsResponseCoverageType0
    from ..models.tax_events_response_window_type_0 import TaxEventsResponseWindowType0


T = TypeVar("T", bound="TaxEventsResponse")


@_attrs_define
class TaxEventsResponse:
    """One page of tax events.

    Attributes:
        events (list[TaxEventDto] | None | Unset): Events in chain order
        next_cursor (None | str | Unset): Pass as cursor to read the next page; null on the last page
        currency (None | str | Unset): The currency of every valueFiat (ISO 4217) Example: EUR.
        window (None | TaxEventsResponseWindowType0 | Unset): {from, toExclusive, timezone}: the range this read covers;
            it can end earlier than asked, where the chain is settled
        coverage (None | TaxEventsResponseCoverageType0 | Unset): {counts, excludes}: counts by coverage code over this
            page's events, and what is never classified
        classifier_version (int | None | Unset): The classification rules version Example: 4.
        computed_at (datetime.datetime | None | Unset): When this page was built
    """

    events: list[TaxEventDto] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    window: None | TaxEventsResponseWindowType0 | Unset = UNSET
    coverage: None | TaxEventsResponseCoverageType0 | Unset = UNSET
    classifier_version: int | None | Unset = UNSET
    computed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tax_events_response_coverage_type_0 import TaxEventsResponseCoverageType0
        from ..models.tax_events_response_window_type_0 import TaxEventsResponseWindowType0

        events: list[dict[str, Any]] | None | Unset
        if isinstance(self.events, Unset):
            events = UNSET
        elif isinstance(self.events, list):
            events = []
            for events_type_0_item_data in self.events:
                events_type_0_item = events_type_0_item_data.to_dict()
                events.append(events_type_0_item)

        else:
            events = self.events

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        window: dict[str, Any] | None | Unset
        if isinstance(self.window, Unset):
            window = UNSET
        elif isinstance(self.window, TaxEventsResponseWindowType0):
            window = self.window.to_dict()
        else:
            window = self.window

        coverage: dict[str, Any] | None | Unset
        if isinstance(self.coverage, Unset):
            coverage = UNSET
        elif isinstance(self.coverage, TaxEventsResponseCoverageType0):
            coverage = self.coverage.to_dict()
        else:
            coverage = self.coverage

        classifier_version: int | None | Unset
        if isinstance(self.classifier_version, Unset):
            classifier_version = UNSET
        else:
            classifier_version = self.classifier_version

        computed_at: None | str | Unset
        if isinstance(self.computed_at, Unset):
            computed_at = UNSET
        elif isinstance(self.computed_at, datetime.datetime):
            computed_at = self.computed_at.isoformat()
        else:
            computed_at = self.computed_at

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
        from ..models.tax_events_response_coverage_type_0 import TaxEventsResponseCoverageType0
        from ..models.tax_events_response_window_type_0 import TaxEventsResponseWindowType0

        d = dict(src_dict)

        def _parse_events(data: object) -> list[TaxEventDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = []
                _events_type_0 = data
                for events_type_0_item_data in _events_type_0:
                    events_type_0_item = TaxEventDto.from_dict(events_type_0_item_data)

                    events_type_0.append(events_type_0_item)

                return events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TaxEventDto] | None | Unset, data)

        events = _parse_events(d.pop("events", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_window(data: object) -> None | TaxEventsResponseWindowType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                window_type_0 = TaxEventsResponseWindowType0.from_dict(data)

                return window_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaxEventsResponseWindowType0 | Unset, data)

        window = _parse_window(d.pop("window", UNSET))

        def _parse_coverage(data: object) -> None | TaxEventsResponseCoverageType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                coverage_type_0 = TaxEventsResponseCoverageType0.from_dict(data)

                return coverage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaxEventsResponseCoverageType0 | Unset, data)

        coverage = _parse_coverage(d.pop("coverage", UNSET))

        def _parse_classifier_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        classifier_version = _parse_classifier_version(d.pop("classifierVersion", UNSET))

        def _parse_computed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                computed_at_type_0 = datetime.datetime.fromisoformat(data)

                return computed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        computed_at = _parse_computed_at(d.pop("computedAt", UNSET))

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
