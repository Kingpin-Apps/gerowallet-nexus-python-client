from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_oracle_price_confidence import MarketDataOraclePriceConfidence
from ..models.market_data_oracle_price_reasons_type_0_item import MarketDataOraclePriceReasonsType0Item
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_exclusion import MarketDataExclusion
    from ..models.market_data_reference import MarketDataReference
    from ..models.market_data_source import MarketDataSource


T = TypeVar("T", bound="MarketDataOraclePrice")


@_attrs_define
class MarketDataOraclePrice:
    """
    Attributes:
        price_ada (float | None | Unset):
        sources (list[MarketDataSource] | None | Unset):
        confidence (MarketDataOraclePriceConfidence | Unset):
        clamped_from_ada (float | None | Unset):
        reference_ada (float | None | Unset):
        as_of_epoch_sec (int | None | Unset):
        reasons (list[MarketDataOraclePriceReasonsType0Item] | None | Unset):
        spread_fraction (float | None | Unset):
        independent_source_count (int | None | Unset):
        dominant_liquidity_share (float | None | Unset):
        oldest_source_epoch_sec (int | None | Unset):
        reference (MarketDataReference | None | Unset):
        exclusions (list[MarketDataExclusion] | None | Unset):
        validated_at_epoch_sec (int | None | Unset):
        validated_through_slot (int | None | Unset):
    """

    price_ada: float | None | Unset = UNSET
    sources: list[MarketDataSource] | None | Unset = UNSET
    confidence: MarketDataOraclePriceConfidence | Unset = UNSET
    clamped_from_ada: float | None | Unset = UNSET
    reference_ada: float | None | Unset = UNSET
    as_of_epoch_sec: int | None | Unset = UNSET
    reasons: list[MarketDataOraclePriceReasonsType0Item] | None | Unset = UNSET
    spread_fraction: float | None | Unset = UNSET
    independent_source_count: int | None | Unset = UNSET
    dominant_liquidity_share: float | None | Unset = UNSET
    oldest_source_epoch_sec: int | None | Unset = UNSET
    reference: MarketDataReference | None | Unset = UNSET
    exclusions: list[MarketDataExclusion] | None | Unset = UNSET
    validated_at_epoch_sec: int | None | Unset = UNSET
    validated_through_slot: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_reference import MarketDataReference

        price_ada: float | None | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        sources: list[dict[str, Any]] | None | Unset
        if isinstance(self.sources, Unset):
            sources = UNSET
        elif isinstance(self.sources, list):
            sources = []
            for sources_type_0_item_data in self.sources:
                sources_type_0_item = sources_type_0_item_data.to_dict()
                sources.append(sources_type_0_item)

        else:
            sources = self.sources

        confidence: str | Unset = UNSET
        if not isinstance(self.confidence, Unset):
            confidence = self.confidence.value

        clamped_from_ada: float | None | Unset
        if isinstance(self.clamped_from_ada, Unset):
            clamped_from_ada = UNSET
        else:
            clamped_from_ada = self.clamped_from_ada

        reference_ada: float | None | Unset
        if isinstance(self.reference_ada, Unset):
            reference_ada = UNSET
        else:
            reference_ada = self.reference_ada

        as_of_epoch_sec: int | None | Unset
        if isinstance(self.as_of_epoch_sec, Unset):
            as_of_epoch_sec = UNSET
        else:
            as_of_epoch_sec = self.as_of_epoch_sec

        reasons: list[str] | None | Unset
        if isinstance(self.reasons, Unset):
            reasons = UNSET
        elif isinstance(self.reasons, list):
            reasons = []
            for reasons_type_0_item_data in self.reasons:
                reasons_type_0_item = reasons_type_0_item_data.value
                reasons.append(reasons_type_0_item)

        else:
            reasons = self.reasons

        spread_fraction: float | None | Unset
        if isinstance(self.spread_fraction, Unset):
            spread_fraction = UNSET
        else:
            spread_fraction = self.spread_fraction

        independent_source_count: int | None | Unset
        if isinstance(self.independent_source_count, Unset):
            independent_source_count = UNSET
        else:
            independent_source_count = self.independent_source_count

        dominant_liquidity_share: float | None | Unset
        if isinstance(self.dominant_liquidity_share, Unset):
            dominant_liquidity_share = UNSET
        else:
            dominant_liquidity_share = self.dominant_liquidity_share

        oldest_source_epoch_sec: int | None | Unset
        if isinstance(self.oldest_source_epoch_sec, Unset):
            oldest_source_epoch_sec = UNSET
        else:
            oldest_source_epoch_sec = self.oldest_source_epoch_sec

        reference: dict[str, Any] | None | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        elif isinstance(self.reference, MarketDataReference):
            reference = self.reference.to_dict()
        else:
            reference = self.reference

        exclusions: list[dict[str, Any]] | None | Unset
        if isinstance(self.exclusions, Unset):
            exclusions = UNSET
        elif isinstance(self.exclusions, list):
            exclusions = []
            for exclusions_type_0_item_data in self.exclusions:
                exclusions_type_0_item = exclusions_type_0_item_data.to_dict()
                exclusions.append(exclusions_type_0_item)

        else:
            exclusions = self.exclusions

        validated_at_epoch_sec: int | None | Unset
        if isinstance(self.validated_at_epoch_sec, Unset):
            validated_at_epoch_sec = UNSET
        else:
            validated_at_epoch_sec = self.validated_at_epoch_sec

        validated_through_slot: int | None | Unset
        if isinstance(self.validated_through_slot, Unset):
            validated_through_slot = UNSET
        else:
            validated_through_slot = self.validated_through_slot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if sources is not UNSET:
            field_dict["sources"] = sources
        if confidence is not UNSET:
            field_dict["confidence"] = confidence
        if clamped_from_ada is not UNSET:
            field_dict["clampedFromAda"] = clamped_from_ada
        if reference_ada is not UNSET:
            field_dict["referenceAda"] = reference_ada
        if as_of_epoch_sec is not UNSET:
            field_dict["asOfEpochSec"] = as_of_epoch_sec
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if spread_fraction is not UNSET:
            field_dict["spreadFraction"] = spread_fraction
        if independent_source_count is not UNSET:
            field_dict["independentSourceCount"] = independent_source_count
        if dominant_liquidity_share is not UNSET:
            field_dict["dominantLiquidityShare"] = dominant_liquidity_share
        if oldest_source_epoch_sec is not UNSET:
            field_dict["oldestSourceEpochSec"] = oldest_source_epoch_sec
        if reference is not UNSET:
            field_dict["reference"] = reference
        if exclusions is not UNSET:
            field_dict["exclusions"] = exclusions
        if validated_at_epoch_sec is not UNSET:
            field_dict["validatedAtEpochSec"] = validated_at_epoch_sec
        if validated_through_slot is not UNSET:
            field_dict["validatedThroughSlot"] = validated_through_slot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_exclusion import MarketDataExclusion
        from ..models.market_data_reference import MarketDataReference
        from ..models.market_data_source import MarketDataSource

        d = dict(src_dict)

        def _parse_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_sources(data: object) -> list[MarketDataSource] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = []
                _sources_type_0 = data
                for sources_type_0_item_data in _sources_type_0:
                    sources_type_0_item = MarketDataSource.from_dict(sources_type_0_item_data)

                    sources_type_0.append(sources_type_0_item)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataSource] | None | Unset, data)

        sources = _parse_sources(d.pop("sources", UNSET))

        _confidence = d.pop("confidence", UNSET)
        confidence: MarketDataOraclePriceConfidence | Unset
        if isinstance(_confidence, Unset):
            confidence = UNSET
        else:
            confidence = MarketDataOraclePriceConfidence(_confidence)

        def _parse_clamped_from_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        clamped_from_ada = _parse_clamped_from_ada(d.pop("clampedFromAda", UNSET))

        def _parse_reference_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reference_ada = _parse_reference_ada(d.pop("referenceAda", UNSET))

        def _parse_as_of_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        as_of_epoch_sec = _parse_as_of_epoch_sec(d.pop("asOfEpochSec", UNSET))

        def _parse_reasons(data: object) -> list[MarketDataOraclePriceReasonsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasons_type_0 = []
                _reasons_type_0 = data
                for reasons_type_0_item_data in _reasons_type_0:
                    reasons_type_0_item = MarketDataOraclePriceReasonsType0Item(reasons_type_0_item_data)

                    reasons_type_0.append(reasons_type_0_item)

                return reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataOraclePriceReasonsType0Item] | None | Unset, data)

        reasons = _parse_reasons(d.pop("reasons", UNSET))

        def _parse_spread_fraction(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        spread_fraction = _parse_spread_fraction(d.pop("spreadFraction", UNSET))

        def _parse_independent_source_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        independent_source_count = _parse_independent_source_count(d.pop("independentSourceCount", UNSET))

        def _parse_dominant_liquidity_share(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dominant_liquidity_share = _parse_dominant_liquidity_share(d.pop("dominantLiquidityShare", UNSET))

        def _parse_oldest_source_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        oldest_source_epoch_sec = _parse_oldest_source_epoch_sec(d.pop("oldestSourceEpochSec", UNSET))

        def _parse_reference(data: object) -> MarketDataReference | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reference_type_0 = MarketDataReference.from_dict(data)

                return reference_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataReference | None | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))

        def _parse_exclusions(data: object) -> list[MarketDataExclusion] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclusions_type_0 = []
                _exclusions_type_0 = data
                for exclusions_type_0_item_data in _exclusions_type_0:
                    exclusions_type_0_item = MarketDataExclusion.from_dict(exclusions_type_0_item_data)

                    exclusions_type_0.append(exclusions_type_0_item)

                return exclusions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataExclusion] | None | Unset, data)

        exclusions = _parse_exclusions(d.pop("exclusions", UNSET))

        def _parse_validated_at_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validated_at_epoch_sec = _parse_validated_at_epoch_sec(d.pop("validatedAtEpochSec", UNSET))

        def _parse_validated_through_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validated_through_slot = _parse_validated_through_slot(d.pop("validatedThroughSlot", UNSET))

        market_data_oracle_price = cls(
            price_ada=price_ada,
            sources=sources,
            confidence=confidence,
            clamped_from_ada=clamped_from_ada,
            reference_ada=reference_ada,
            as_of_epoch_sec=as_of_epoch_sec,
            reasons=reasons,
            spread_fraction=spread_fraction,
            independent_source_count=independent_source_count,
            dominant_liquidity_share=dominant_liquidity_share,
            oldest_source_epoch_sec=oldest_source_epoch_sec,
            reference=reference,
            exclusions=exclusions,
            validated_at_epoch_sec=validated_at_epoch_sec,
            validated_through_slot=validated_through_slot,
        )

        market_data_oracle_price.additional_properties = d
        return market_data_oracle_price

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
