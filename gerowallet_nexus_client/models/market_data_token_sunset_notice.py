from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataTokenSunsetNotice")


@_attrs_define
class MarketDataTokenSunsetNotice:
    """The token's issuer has announced it is winding down. Holders should redeem or sell before sunsetAt. After it, the
    aggregator no longer quotes buying the token; selling stays open.

        Attributes:
            sunset_at (datetime.datetime | Unset): When the issuer stops supporting the token (UTC).
            notice (str | Unset): One-line notice for holders.
            url (str | Unset): Where holders redeem or read more.
            wound_down (bool | Unset): True once sunsetAt has passed.
    """

    sunset_at: datetime.datetime | Unset = UNSET
    notice: str | Unset = UNSET
    url: str | Unset = UNSET
    wound_down: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sunset_at: str | Unset = UNSET
        if not isinstance(self.sunset_at, Unset):
            sunset_at = self.sunset_at.isoformat()

        notice = self.notice

        url = self.url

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
        _sunset_at = d.pop("sunsetAt", UNSET)
        sunset_at: datetime.datetime | Unset
        if isinstance(_sunset_at, Unset):
            sunset_at = UNSET
        else:
            sunset_at = datetime.datetime.fromisoformat(_sunset_at)

        notice = d.pop("notice", UNSET)

        url = d.pop("url", UNSET)

        wound_down = d.pop("woundDown", UNSET)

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
