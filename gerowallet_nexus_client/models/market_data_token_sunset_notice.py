from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTokenSunsetNotice")


@_attrs_define
class MarketDataTokenSunsetNotice:
    """The token's issuer has announced it is winding down. Holders should redeem or sell before sunsetAt. After it, the
    aggregator no longer quotes buying the token; selling stays open.

        Attributes:
            sunset_at (datetime.datetime | None | Unset): When the issuer stops supporting the token (UTC).
            notice (None | str | Unset): One-line notice for holders.
            url (None | str | Unset): Where holders redeem or read more.
            wound_down (bool | None | Unset): True once sunsetAt has passed.
    """

    sunset_at: datetime.datetime | None | Unset = UNSET
    notice: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    wound_down: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sunset_at: None | str | Unset
        if isinstance(self.sunset_at, Unset):
            sunset_at = UNSET
        elif isinstance(self.sunset_at, datetime.datetime):
            sunset_at = self.sunset_at.isoformat()
        else:
            sunset_at = self.sunset_at

        notice: None | str | Unset
        if isinstance(self.notice, Unset):
            notice = UNSET
        else:
            notice = self.notice

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        wound_down: bool | None | Unset
        if isinstance(self.wound_down, Unset):
            wound_down = UNSET
        else:
            wound_down = self.wound_down

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sunset_at is not UNSET:
            field_dict["sunsetAt"] = sunset_at
        if notice is not UNSET:
            field_dict["notice"] = notice
        if url is not UNSET:
            field_dict["url"] = url
        if wound_down is not UNSET:
            field_dict["woundDown"] = wound_down

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_sunset_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sunset_at_type_0 = datetime.datetime.fromisoformat(data)

                return sunset_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sunset_at = _parse_sunset_at(d.pop("sunsetAt", UNSET))

        def _parse_notice(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notice = _parse_notice(d.pop("notice", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_wound_down(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        wound_down = _parse_wound_down(d.pop("woundDown", UNSET))

        market_data_token_sunset_notice = cls(
            sunset_at=sunset_at,
            notice=notice,
            url=url,
            wound_down=wound_down,
        )

        market_data_token_sunset_notice.additional_properties = d
        return market_data_token_sunset_notice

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
