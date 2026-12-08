from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSource")


@_attrs_define
class MarketDataSource:
    """
    Attributes:
        dex (None | str | Unset):
        price_ada (float | None | Unset):
        tvl_ada (float | None | Unset):
        updated_epoch_sec (int | None | Unset):
        pool_id (None | str | Unset):
        pool_utxo (None | str | Unset):
        pool_state_slot (int | None | Unset):
        pool_state_epoch_sec (int | None | Unset):
        validated_at_epoch_sec (int | None | Unset):
        validated_through_slot (int | None | Unset):
        decimal_provenance (None | str | Unset):
    """

    dex: None | str | Unset = UNSET
    price_ada: float | None | Unset = UNSET
    tvl_ada: float | None | Unset = UNSET
    updated_epoch_sec: int | None | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    pool_utxo: None | str | Unset = UNSET
    pool_state_slot: int | None | Unset = UNSET
    pool_state_epoch_sec: int | None | Unset = UNSET
    validated_at_epoch_sec: int | None | Unset = UNSET
    validated_through_slot: int | None | Unset = UNSET
    decimal_provenance: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        price_ada: float | None | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        tvl_ada: float | None | Unset
        if isinstance(self.tvl_ada, Unset):
            tvl_ada = UNSET
        else:
            tvl_ada = self.tvl_ada

        updated_epoch_sec: int | None | Unset
        if isinstance(self.updated_epoch_sec, Unset):
            updated_epoch_sec = UNSET
        else:
            updated_epoch_sec = self.updated_epoch_sec

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        pool_utxo: None | str | Unset
        if isinstance(self.pool_utxo, Unset):
            pool_utxo = UNSET
        else:
            pool_utxo = self.pool_utxo

        pool_state_slot: int | None | Unset
        if isinstance(self.pool_state_slot, Unset):
            pool_state_slot = UNSET
        else:
            pool_state_slot = self.pool_state_slot

        pool_state_epoch_sec: int | None | Unset
        if isinstance(self.pool_state_epoch_sec, Unset):
            pool_state_epoch_sec = UNSET
        else:
            pool_state_epoch_sec = self.pool_state_epoch_sec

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

        decimal_provenance: None | str | Unset
        if isinstance(self.decimal_provenance, Unset):
            decimal_provenance = UNSET
        else:
            decimal_provenance = self.decimal_provenance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dex is not UNSET:
            field_dict["dex"] = dex
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if tvl_ada is not UNSET:
            field_dict["tvlAda"] = tvl_ada
        if updated_epoch_sec is not UNSET:
            field_dict["updatedEpochSec"] = updated_epoch_sec
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if pool_utxo is not UNSET:
            field_dict["poolUtxo"] = pool_utxo
        if pool_state_slot is not UNSET:
            field_dict["poolStateSlot"] = pool_state_slot
        if pool_state_epoch_sec is not UNSET:
            field_dict["poolStateEpochSec"] = pool_state_epoch_sec
        if validated_at_epoch_sec is not UNSET:
            field_dict["validatedAtEpochSec"] = validated_at_epoch_sec
        if validated_through_slot is not UNSET:
            field_dict["validatedThroughSlot"] = validated_through_slot
        if decimal_provenance is not UNSET:
            field_dict["decimalProvenance"] = decimal_provenance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl_ada = _parse_tvl_ada(d.pop("tvlAda", UNSET))

        def _parse_updated_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        updated_epoch_sec = _parse_updated_epoch_sec(d.pop("updatedEpochSec", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_pool_utxo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_utxo = _parse_pool_utxo(d.pop("poolUtxo", UNSET))

        def _parse_pool_state_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pool_state_slot = _parse_pool_state_slot(d.pop("poolStateSlot", UNSET))

        def _parse_pool_state_epoch_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pool_state_epoch_sec = _parse_pool_state_epoch_sec(d.pop("poolStateEpochSec", UNSET))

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

        def _parse_decimal_provenance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        decimal_provenance = _parse_decimal_provenance(d.pop("decimalProvenance", UNSET))

        market_data_source = cls(
            dex=dex,
            price_ada=price_ada,
            tvl_ada=tvl_ada,
            updated_epoch_sec=updated_epoch_sec,
            pool_id=pool_id,
            pool_utxo=pool_utxo,
            pool_state_slot=pool_state_slot,
            pool_state_epoch_sec=pool_state_epoch_sec,
            validated_at_epoch_sec=validated_at_epoch_sec,
            validated_through_slot=validated_through_slot,
            decimal_provenance=decimal_provenance,
        )

        market_data_source.additional_properties = d
        return market_data_source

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
