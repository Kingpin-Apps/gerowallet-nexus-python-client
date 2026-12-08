from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_exclusion import MarketDataExclusion


T = TypeVar("T", bound="MarketDataWalletTradesCoverage")


@_attrs_define
class MarketDataWalletTradesCoverage:
    """What the list includes and what it deliberately leaves out. The same on every page.

    Attributes:
        rule_version (int | None | Unset): Version of the rules below. Bumped whenever what counts as a trade changes.
        includes (list[str] | None | Unset): Classes of trade the list covers in this deployment.
        excludes (list[MarketDataExclusion] | None | Unset): Classes of trade the list never covers, with a note a
            client can show verbatim.
        enrichment_degraded (bool | None | Unset): True when an enrichment lookup failed: some ticker, decimals,
            marketPriceAda, aggregator or venue fields may be null or empty. No row is ever dropped for it, and such a list
            is not cached.
    """

    rule_version: int | None | Unset = UNSET
    includes: list[str] | None | Unset = UNSET
    excludes: list[MarketDataExclusion] | None | Unset = UNSET
    enrichment_degraded: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rule_version: int | None | Unset
        if isinstance(self.rule_version, Unset):
            rule_version = UNSET
        else:
            rule_version = self.rule_version

        includes: list[str] | None | Unset
        if isinstance(self.includes, Unset):
            includes = UNSET
        elif isinstance(self.includes, list):
            includes = self.includes

        else:
            includes = self.includes

        excludes: list[dict[str, Any]] | None | Unset
        if isinstance(self.excludes, Unset):
            excludes = UNSET
        elif isinstance(self.excludes, list):
            excludes = []
            for excludes_type_0_item_data in self.excludes:
                excludes_type_0_item = excludes_type_0_item_data.to_dict()
                excludes.append(excludes_type_0_item)

        else:
            excludes = self.excludes

        enrichment_degraded: bool | None | Unset
        if isinstance(self.enrichment_degraded, Unset):
            enrichment_degraded = UNSET
        else:
            enrichment_degraded = self.enrichment_degraded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rule_version is not UNSET:
            field_dict["ruleVersion"] = rule_version
        if includes is not UNSET:
            field_dict["includes"] = includes
        if excludes is not UNSET:
            field_dict["excludes"] = excludes
        if enrichment_degraded is not UNSET:
            field_dict["enrichmentDegraded"] = enrichment_degraded

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_exclusion import MarketDataExclusion

        d = dict(src_dict)

        def _parse_rule_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rule_version = _parse_rule_version(d.pop("ruleVersion", UNSET))

        def _parse_includes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                includes_type_0 = cast(list[str], data)

                return includes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        includes = _parse_includes(d.pop("includes", UNSET))

        def _parse_excludes(data: object) -> list[MarketDataExclusion] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                excludes_type_0 = []
                _excludes_type_0 = data
                for excludes_type_0_item_data in _excludes_type_0:
                    excludes_type_0_item = MarketDataExclusion.from_dict(excludes_type_0_item_data)

                    excludes_type_0.append(excludes_type_0_item)

                return excludes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataExclusion] | None | Unset, data)

        excludes = _parse_excludes(d.pop("excludes", UNSET))

        def _parse_enrichment_degraded(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enrichment_degraded = _parse_enrichment_degraded(d.pop("enrichmentDegraded", UNSET))

        market_data_wallet_trades_coverage = cls(
            rule_version=rule_version,
            includes=includes,
            excludes=excludes,
            enrichment_degraded=enrichment_degraded,
        )

        market_data_wallet_trades_coverage.additional_properties = d
        return market_data_wallet_trades_coverage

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
