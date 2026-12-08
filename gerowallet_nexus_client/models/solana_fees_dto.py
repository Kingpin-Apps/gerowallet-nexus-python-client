from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.priority_fees import PriorityFees


T = TypeVar("T", bound="SolanaFeesDto")


@_attrs_define
class SolanaFeesDto:
    """Base fee and recent prioritization-fee statistics

    Attributes:
        base_fee_lamports_per_signature (int | Unset): Base fee per signature, lamports Example: 5000.
        slots_sampled (int | Unset): Number of recent slots sampled Example: 150.
        min_slot (int | None | Unset):
        max_slot (int | None | Unset):
        prioritization_fee_micro_lamports (PriorityFees | Unset): Per-slot minimum prioritization fee that landed,
            micro-lamports per compute unit
    """

    base_fee_lamports_per_signature: int | Unset = UNSET
    slots_sampled: int | Unset = UNSET
    min_slot: int | None | Unset = UNSET
    max_slot: int | None | Unset = UNSET
    prioritization_fee_micro_lamports: PriorityFees | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_fee_lamports_per_signature = self.base_fee_lamports_per_signature

        slots_sampled = self.slots_sampled

        min_slot: int | None | Unset
        if isinstance(self.min_slot, Unset):
            min_slot = UNSET
        else:
            min_slot = self.min_slot

        max_slot: int | None | Unset
        if isinstance(self.max_slot, Unset):
            max_slot = UNSET
        else:
            max_slot = self.max_slot

        prioritization_fee_micro_lamports: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prioritization_fee_micro_lamports, Unset):
            prioritization_fee_micro_lamports = self.prioritization_fee_micro_lamports.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if base_fee_lamports_per_signature is not UNSET:
            field_dict["baseFeeLamportsPerSignature"] = base_fee_lamports_per_signature
        if slots_sampled is not UNSET:
            field_dict["slotsSampled"] = slots_sampled
        if min_slot is not UNSET:
            field_dict["minSlot"] = min_slot
        if max_slot is not UNSET:
            field_dict["maxSlot"] = max_slot
        if prioritization_fee_micro_lamports is not UNSET:
            field_dict["prioritizationFeeMicroLamports"] = prioritization_fee_micro_lamports

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.priority_fees import PriorityFees

        d = dict(src_dict)
        base_fee_lamports_per_signature = d.pop("baseFeeLamportsPerSignature", UNSET)

        slots_sampled = d.pop("slotsSampled", UNSET)

        def _parse_min_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_slot = _parse_min_slot(d.pop("minSlot", UNSET))

        def _parse_max_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_slot = _parse_max_slot(d.pop("maxSlot", UNSET))

        _prioritization_fee_micro_lamports = d.pop("prioritizationFeeMicroLamports", UNSET)
        prioritization_fee_micro_lamports: PriorityFees | Unset
        if isinstance(_prioritization_fee_micro_lamports, Unset):
            prioritization_fee_micro_lamports = UNSET
        else:
            prioritization_fee_micro_lamports = PriorityFees.from_dict(_prioritization_fee_micro_lamports)

        solana_fees_dto = cls(
            base_fee_lamports_per_signature=base_fee_lamports_per_signature,
            slots_sampled=slots_sampled,
            min_slot=min_slot,
            max_slot=max_slot,
            prioritization_fee_micro_lamports=prioritization_fee_micro_lamports,
        )

        solana_fees_dto.additional_properties = d
        return solana_fees_dto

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
