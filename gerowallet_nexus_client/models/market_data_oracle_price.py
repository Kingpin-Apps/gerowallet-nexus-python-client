from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_oracle_price_confidence import MarketDataOraclePriceConfidence
from ..models.market_data_oracle_price_reasons_item import MarketDataOraclePriceReasonsItem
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
        price_ada (float | Unset):
        sources (list[MarketDataSource] | Unset):
        confidence (MarketDataOraclePriceConfidence | Unset):
        clamped_from_ada (float | Unset):
        reference_ada (float | Unset):
        as_of_epoch_sec (int | Unset):
        reasons (list[MarketDataOraclePriceReasonsItem] | Unset):
        spread_fraction (float | Unset):
        independent_source_count (int | Unset):
        dominant_liquidity_share (float | Unset):
        oldest_source_epoch_sec (int | Unset):
        reference (MarketDataReference | Unset):
        exclusions (list[MarketDataExclusion] | Unset):
        validated_at_epoch_sec (int | Unset):
        validated_through_slot (int | Unset):
    """

    price_ada: float | Unset = UNSET
    sources: list[MarketDataSource] | Unset = UNSET
    confidence: MarketDataOraclePriceConfidence | Unset = UNSET
    clamped_from_ada: float | Unset = UNSET
    reference_ada: float | Unset = UNSET
    as_of_epoch_sec: int | Unset = UNSET
    reasons: list[MarketDataOraclePriceReasonsItem] | Unset = UNSET
    spread_fraction: float | Unset = UNSET
    independent_source_count: int | Unset = UNSET
    dominant_liquidity_share: float | Unset = UNSET
    oldest_source_epoch_sec: int | Unset = UNSET
    reference: MarketDataReference | Unset = UNSET
    exclusions: list[MarketDataExclusion] | Unset = UNSET
    validated_at_epoch_sec: int | Unset = UNSET
    validated_through_slot: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_ada = self.price_ada

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        confidence: str | Unset = UNSET
        if not isinstance(self.confidence, Unset):
            confidence = self.confidence.value

        clamped_from_ada = self.clamped_from_ada

        reference_ada = self.reference_ada

        as_of_epoch_sec = self.as_of_epoch_sec

        reasons: list[str] | Unset = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = []
            for reasons_item_data in self.reasons:
                reasons_item = reasons_item_data.value
                reasons.append(reasons_item)

        spread_fraction = self.spread_fraction

        independent_source_count = self.independent_source_count

        dominant_liquidity_share = self.dominant_liquidity_share

        oldest_source_epoch_sec = self.oldest_source_epoch_sec

        reference: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reference, Unset):
            reference = self.reference.to_dict()

        exclusions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exclusions, Unset):
            exclusions = []
            for exclusions_item_data in self.exclusions:
                exclusions_item = exclusions_item_data.to_dict()
                exclusions.append(exclusions_item)

        validated_at_epoch_sec = self.validated_at_epoch_sec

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
        price_ada = d.pop("priceAda", UNSET)

        _sources = d.pop("sources", UNSET)
        sources: list[MarketDataSource] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = MarketDataSource.from_dict(sources_item_data)

                sources.append(sources_item)

        _confidence = d.pop("confidence", UNSET)
        confidence: MarketDataOraclePriceConfidence | Unset
        if isinstance(_confidence, Unset):
            confidence = UNSET
        else:
            confidence = MarketDataOraclePriceConfidence(_confidence)

        clamped_from_ada = d.pop("clampedFromAda", UNSET)

        reference_ada = d.pop("referenceAda", UNSET)

        as_of_epoch_sec = d.pop("asOfEpochSec", UNSET)

        _reasons = d.pop("reasons", UNSET)
        reasons: list[MarketDataOraclePriceReasonsItem] | Unset = UNSET
        if _reasons is not UNSET:
            reasons = []
            for reasons_item_data in _reasons:
                reasons_item = MarketDataOraclePriceReasonsItem(reasons_item_data)

                reasons.append(reasons_item)

        spread_fraction = d.pop("spreadFraction", UNSET)

        independent_source_count = d.pop("independentSourceCount", UNSET)

        dominant_liquidity_share = d.pop("dominantLiquidityShare", UNSET)

        oldest_source_epoch_sec = d.pop("oldestSourceEpochSec", UNSET)

        _reference = d.pop("reference", UNSET)
        reference: MarketDataReference | Unset
        if isinstance(_reference, Unset):
            reference = UNSET
        else:
            reference = MarketDataReference.from_dict(_reference)

        _exclusions = d.pop("exclusions", UNSET)
        exclusions: list[MarketDataExclusion] | Unset = UNSET
        if _exclusions is not UNSET:
            exclusions = []
            for exclusions_item_data in _exclusions:
                exclusions_item = MarketDataExclusion.from_dict(exclusions_item_data)

                exclusions.append(exclusions_item)

        validated_at_epoch_sec = d.pop("validatedAtEpochSec", UNSET)

        validated_through_slot = d.pop("validatedThroughSlot", UNSET)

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
