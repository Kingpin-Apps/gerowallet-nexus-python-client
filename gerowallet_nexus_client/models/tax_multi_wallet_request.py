from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaxMultiWalletRequest")


@_attrs_define
class TaxMultiWalletRequest:
    """Several wallets read as one set. Transfers between them are INTERNAL_TRANSFER events.

    Attributes:
        stake_addresses (list[str] | None | Unset): Stake addresses (stake1...); at most 20 by default, counted after
            duplicates are removed
        country (None | str | Unset): ISO 3166 country code; sets the currency, tax-year window and time zone Example:
            GB.
        tax_year (int | None | Unset): The year in which the country's tax year starts Example: 2025.
        from_ (None | str | Unset): Range start, ISO 8601 date or instant, or unix seconds; overrides taxYear
        to (None | str | Unset): Range end (inclusive), ISO 8601 date or instant, or unix seconds; overrides taxYear
        currency (None | str | Unset): ISO 4217 currency for valueFiat; overrides the country's Example: EUR.
        timezone (None | str | Unset): IANA time zone for the window boundaries; overrides the country's Example:
            Europe/London.
        cursor (None | str | Unset): nextCursor from the previous page; absent or empty for the first page
        limit (int | None | Unset): Transactions per page, at least 1; default 100, maximum 500 by default Example: 100.
        format_ (None | str | Unset): json (default) or csv Example: json.
    """

    stake_addresses: list[str] | None | Unset = UNSET
    country: None | str | Unset = UNSET
    tax_year: int | None | Unset = UNSET
    from_: None | str | Unset = UNSET
    to: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    timezone: None | str | Unset = UNSET
    cursor: None | str | Unset = UNSET
    limit: int | None | Unset = UNSET
    format_: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_addresses: list[str] | None | Unset
        if isinstance(self.stake_addresses, Unset):
            stake_addresses = UNSET
        elif isinstance(self.stake_addresses, list):
            stake_addresses = self.stake_addresses

        else:
            stake_addresses = self.stake_addresses

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        tax_year: int | None | Unset
        if isinstance(self.tax_year, Unset):
            tax_year = UNSET
        else:
            tax_year = self.tax_year

        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        else:
            from_ = self.from_

        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        else:
            to = self.to

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        format_: None | str | Unset
        if isinstance(self.format_, Unset):
            format_ = UNSET
        else:
            format_ = self.format_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_addresses is not UNSET:
            field_dict["stakeAddresses"] = stake_addresses
        if country is not UNSET:
            field_dict["country"] = country
        if tax_year is not UNSET:
            field_dict["taxYear"] = tax_year
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if currency is not UNSET:
            field_dict["currency"] = currency
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if limit is not UNSET:
            field_dict["limit"] = limit
        if format_ is not UNSET:
            field_dict["format"] = format_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_stake_addresses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stake_addresses_type_0 = cast(list[str], data)

                return stake_addresses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        stake_addresses = _parse_stake_addresses(d.pop("stakeAddresses", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))

        def _parse_tax_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tax_year = _parse_tax_year(d.pop("taxYear", UNSET))

        def _parse_from_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))

        def _parse_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to = _parse_to(d.pop("to", UNSET))

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_format_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        format_ = _parse_format_(d.pop("format", UNSET))

        tax_multi_wallet_request = cls(
            stake_addresses=stake_addresses,
            country=country,
            tax_year=tax_year,
            from_=from_,
            to=to,
            currency=currency,
            timezone=timezone,
            cursor=cursor,
            limit=limit,
            format_=format_,
        )

        tax_multi_wallet_request.additional_properties = d
        return tax_multi_wallet_request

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
