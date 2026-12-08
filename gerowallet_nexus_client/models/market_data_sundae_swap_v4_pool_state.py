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
        module_hash (None | str | Unset):
        module_state_hex (None | str | Unset):
        pool_datum_cbor_hex (None | str | Unset):
        fee_numerator (int | None | Unset):
        fee_denominator (int | None | Unset):
        price_numerators (list[int] | None | Unset):
        rate_numerators (list[int] | None | Unset):
        rate_denominators (list[int] | None | Unset):
        amplification (int | None | Unset):
        schema_version (None | str | Unset):
        source (None | str | Unset):
    """

    curve_type: MarketDataSundaeSwapV4PoolStateCurveType | Unset = UNSET
    module_hash: None | str | Unset = UNSET
    module_state_hex: None | str | Unset = UNSET
    pool_datum_cbor_hex: None | str | Unset = UNSET
    fee_numerator: int | None | Unset = UNSET
    fee_denominator: int | None | Unset = UNSET
    price_numerators: list[int] | None | Unset = UNSET
    rate_numerators: list[int] | None | Unset = UNSET
    rate_denominators: list[int] | None | Unset = UNSET
    amplification: int | None | Unset = UNSET
    schema_version: None | str | Unset = UNSET
    source: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        curve_type: str | Unset = UNSET
        if not isinstance(self.curve_type, Unset):
            curve_type = self.curve_type.value

        module_hash: None | str | Unset
        if isinstance(self.module_hash, Unset):
            module_hash = UNSET
        else:
            module_hash = self.module_hash

        module_state_hex: None | str | Unset
        if isinstance(self.module_state_hex, Unset):
            module_state_hex = UNSET
        else:
            module_state_hex = self.module_state_hex

        pool_datum_cbor_hex: None | str | Unset
        if isinstance(self.pool_datum_cbor_hex, Unset):
            pool_datum_cbor_hex = UNSET
        else:
            pool_datum_cbor_hex = self.pool_datum_cbor_hex

        fee_numerator: int | None | Unset
        if isinstance(self.fee_numerator, Unset):
            fee_numerator = UNSET
        else:
            fee_numerator = self.fee_numerator

        fee_denominator: int | None | Unset
        if isinstance(self.fee_denominator, Unset):
            fee_denominator = UNSET
        else:
            fee_denominator = self.fee_denominator

        price_numerators: list[int] | None | Unset
        if isinstance(self.price_numerators, Unset):
            price_numerators = UNSET
        elif isinstance(self.price_numerators, list):
            price_numerators = self.price_numerators

        else:
            price_numerators = self.price_numerators

        rate_numerators: list[int] | None | Unset
        if isinstance(self.rate_numerators, Unset):
            rate_numerators = UNSET
        elif isinstance(self.rate_numerators, list):
            rate_numerators = self.rate_numerators

        else:
            rate_numerators = self.rate_numerators

        rate_denominators: list[int] | None | Unset
        if isinstance(self.rate_denominators, Unset):
            rate_denominators = UNSET
        elif isinstance(self.rate_denominators, list):
            rate_denominators = self.rate_denominators

        else:
            rate_denominators = self.rate_denominators

        amplification: int | None | Unset
        if isinstance(self.amplification, Unset):
            amplification = UNSET
        else:
            amplification = self.amplification

        schema_version: None | str | Unset
        if isinstance(self.schema_version, Unset):
            schema_version = UNSET
        else:
            schema_version = self.schema_version

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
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

        def _parse_module_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        module_hash = _parse_module_hash(d.pop("moduleHash", UNSET))

        def _parse_module_state_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        module_state_hex = _parse_module_state_hex(d.pop("moduleStateHex", UNSET))

        def _parse_pool_datum_cbor_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_datum_cbor_hex = _parse_pool_datum_cbor_hex(d.pop("poolDatumCborHex", UNSET))

        def _parse_fee_numerator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee_numerator = _parse_fee_numerator(d.pop("feeNumerator", UNSET))

        def _parse_fee_denominator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee_denominator = _parse_fee_denominator(d.pop("feeDenominator", UNSET))

        def _parse_price_numerators(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                price_numerators_type_0 = cast(list[int], data)

                return price_numerators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        price_numerators = _parse_price_numerators(d.pop("priceNumerators", UNSET))

        def _parse_rate_numerators(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rate_numerators_type_0 = cast(list[int], data)

                return rate_numerators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        rate_numerators = _parse_rate_numerators(d.pop("rateNumerators", UNSET))

        def _parse_rate_denominators(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rate_denominators_type_0 = cast(list[int], data)

                return rate_denominators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        rate_denominators = _parse_rate_denominators(d.pop("rateDenominators", UNSET))

        def _parse_amplification(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amplification = _parse_amplification(d.pop("amplification", UNSET))

        def _parse_schema_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schema_version = _parse_schema_version(d.pop("schemaVersion", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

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
