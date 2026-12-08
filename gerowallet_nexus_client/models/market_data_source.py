from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSource")


@_attrs_define
class MarketDataSource:
    """
    Attributes:
        dex (str | Unset):
        price_ada (float | Unset):
        tvl_ada (float | Unset):
        updated_epoch_sec (int | Unset):
        pool_id (str | Unset):
        pool_utxo (str | Unset):
        pool_state_slot (int | Unset):
        pool_state_epoch_sec (int | Unset):
        validated_at_epoch_sec (int | Unset):
        validated_through_slot (int | Unset):
        decimal_provenance (str | Unset):
    """

    dex: str | Unset = UNSET
    price_ada: float | Unset = UNSET
    tvl_ada: float | Unset = UNSET
    updated_epoch_sec: int | Unset = UNSET
    pool_id: str | Unset = UNSET
    pool_utxo: str | Unset = UNSET
    pool_state_slot: int | Unset = UNSET
    pool_state_epoch_sec: int | Unset = UNSET
    validated_at_epoch_sec: int | Unset = UNSET
    validated_through_slot: int | Unset = UNSET
    decimal_provenance: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dex = self.dex

        price_ada = self.price_ada

        tvl_ada = self.tvl_ada

        updated_epoch_sec = self.updated_epoch_sec

        pool_id = self.pool_id

        pool_utxo = self.pool_utxo

        pool_state_slot = self.pool_state_slot

        pool_state_epoch_sec = self.pool_state_epoch_sec

        validated_at_epoch_sec = self.validated_at_epoch_sec

        validated_through_slot = self.validated_through_slot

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
        dex = d.pop("dex", UNSET)

        price_ada = d.pop("priceAda", UNSET)

        tvl_ada = d.pop("tvlAda", UNSET)

        updated_epoch_sec = d.pop("updatedEpochSec", UNSET)

        pool_id = d.pop("poolId", UNSET)

        pool_utxo = d.pop("poolUtxo", UNSET)

        pool_state_slot = d.pop("poolStateSlot", UNSET)

        pool_state_epoch_sec = d.pop("poolStateEpochSec", UNSET)

        validated_at_epoch_sec = d.pop("validatedAtEpochSec", UNSET)

        validated_through_slot = d.pop("validatedThroughSlot", UNSET)

        decimal_provenance = d.pop("decimalProvenance", UNSET)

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
