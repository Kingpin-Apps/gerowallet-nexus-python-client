from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_sundae_swap_v4_pool_state_curve_type import MarketDataSundaeSwapV4PoolStateCurveType
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSundaeSwapV4PoolState")


@_attrs_define
class MarketDataSundaeSwapV4PoolState:
    """
    Attributes:
        curve_type (MarketDataSundaeSwapV4PoolStateCurveType | Unset):
        module_hash (str | Unset):
        module_state_hex (str | Unset):
        pool_datum_cbor_hex (str | Unset):
        fee_numerator (int | Unset):
        fee_denominator (int | Unset):
        price_numerators (list[int] | Unset):
        rate_numerators (list[int] | Unset):
        rate_denominators (list[int] | Unset):
        amplification (int | Unset):
        schema_version (str | Unset):
        source (str | Unset):
    """

    curve_type: MarketDataSundaeSwapV4PoolStateCurveType | Unset = UNSET
    module_hash: str | Unset = UNSET
    module_state_hex: str | Unset = UNSET
    pool_datum_cbor_hex: str | Unset = UNSET
    fee_numerator: int | Unset = UNSET
    fee_denominator: int | Unset = UNSET
    price_numerators: list[int] | Unset = UNSET
    rate_numerators: list[int] | Unset = UNSET
    rate_denominators: list[int] | Unset = UNSET
    amplification: int | Unset = UNSET
    schema_version: str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        curve_type: str | Unset = UNSET
        if not isinstance(self.curve_type, Unset):
            curve_type = self.curve_type.value

        module_hash = self.module_hash

        module_state_hex = self.module_state_hex

        pool_datum_cbor_hex = self.pool_datum_cbor_hex

        fee_numerator = self.fee_numerator

        fee_denominator = self.fee_denominator

        price_numerators: list[int] | Unset = UNSET
        if not isinstance(self.price_numerators, Unset):
            price_numerators = self.price_numerators

        rate_numerators: list[int] | Unset = UNSET
        if not isinstance(self.rate_numerators, Unset):
            rate_numerators = self.rate_numerators

        rate_denominators: list[int] | Unset = UNSET
        if not isinstance(self.rate_denominators, Unset):
            rate_denominators = self.rate_denominators

        amplification = self.amplification

        schema_version = self.schema_version

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if curve_type is not UNSET:
            field_dict["curveType"] = curve_type
        if module_hash is not UNSET:
            field_dict["moduleHash"] = module_hash
        if module_state_hex is not UNSET:
            field_dict["moduleStateHex"] = module_state_hex
        if pool_datum_cbor_hex is not UNSET:
            field_dict["poolDatumCborHex"] = pool_datum_cbor_hex
        if fee_numerator is not UNSET:
            field_dict["feeNumerator"] = fee_numerator
        if fee_denominator is not UNSET:
            field_dict["feeDenominator"] = fee_denominator
        if price_numerators is not UNSET:
            field_dict["priceNumerators"] = price_numerators
        if rate_numerators is not UNSET:
            field_dict["rateNumerators"] = rate_numerators
        if rate_denominators is not UNSET:
            field_dict["rateDenominators"] = rate_denominators
        if amplification is not UNSET:
            field_dict["amplification"] = amplification
        if schema_version is not UNSET:
            field_dict["schemaVersion"] = schema_version
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _curve_type = d.pop("curveType", UNSET)
        curve_type: MarketDataSundaeSwapV4PoolStateCurveType | Unset
        if isinstance(_curve_type, Unset):
            curve_type = UNSET
        else:
            curve_type = MarketDataSundaeSwapV4PoolStateCurveType(_curve_type)

        module_hash = d.pop("moduleHash", UNSET)

        module_state_hex = d.pop("moduleStateHex", UNSET)

        pool_datum_cbor_hex = d.pop("poolDatumCborHex", UNSET)

        fee_numerator = d.pop("feeNumerator", UNSET)

        fee_denominator = d.pop("feeDenominator", UNSET)

        price_numerators = cast(list[int], d.pop("priceNumerators", UNSET))

        rate_numerators = cast(list[int], d.pop("rateNumerators", UNSET))

        rate_denominators = cast(list[int], d.pop("rateDenominators", UNSET))

        amplification = d.pop("amplification", UNSET)

        schema_version = d.pop("schemaVersion", UNSET)

        source = d.pop("source", UNSET)

        market_data_sundae_swap_v4_pool_state = cls(
            curve_type=curve_type,
            module_hash=module_hash,
            module_state_hex=module_state_hex,
            pool_datum_cbor_hex=pool_datum_cbor_hex,
            fee_numerator=fee_numerator,
            fee_denominator=fee_denominator,
            price_numerators=price_numerators,
            rate_numerators=rate_numerators,
            rate_denominators=rate_denominators,
            amplification=amplification,
            schema_version=schema_version,
            source=source,
        )

        market_data_sundae_swap_v4_pool_state.additional_properties = d
        return market_data_sundae_swap_v4_pool_state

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
