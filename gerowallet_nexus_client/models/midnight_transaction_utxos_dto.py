from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.midnight_unshielded_utxo_dto import MidnightUnshieldedUtxoDto


T = TypeVar("T", bound="MidnightTransactionUtxosDto")


@_attrs_define
class MidnightTransactionUtxosDto:
    """
    Attributes:
        tx_hash (str | Unset):
        created_outputs (list[MidnightUnshieldedUtxoDto] | Unset):
        spent_outputs (list[MidnightUnshieldedUtxoDto] | Unset):
    """

    tx_hash: str | Unset = UNSET
    created_outputs: list[MidnightUnshieldedUtxoDto] | Unset = UNSET
    spent_outputs: list[MidnightUnshieldedUtxoDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        created_outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.created_outputs, Unset):
            created_outputs = []
            for created_outputs_item_data in self.created_outputs:
                created_outputs_item = created_outputs_item_data.to_dict()
                created_outputs.append(created_outputs_item)

        spent_outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.spent_outputs, Unset):
            spent_outputs = []
            for spent_outputs_item_data in self.spent_outputs:
                spent_outputs_item = spent_outputs_item_data.to_dict()
                spent_outputs.append(spent_outputs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if created_outputs is not UNSET:
            field_dict["created_outputs"] = created_outputs
        if spent_outputs is not UNSET:
            field_dict["spent_outputs"] = spent_outputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.midnight_unshielded_utxo_dto import MidnightUnshieldedUtxoDto

        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        _created_outputs = d.pop("created_outputs", UNSET)
        created_outputs: list[MidnightUnshieldedUtxoDto] | Unset = UNSET
        if _created_outputs is not UNSET:
            created_outputs = []
            for created_outputs_item_data in _created_outputs:
                created_outputs_item = MidnightUnshieldedUtxoDto.from_dict(created_outputs_item_data)

                created_outputs.append(created_outputs_item)

        _spent_outputs = d.pop("spent_outputs", UNSET)
        spent_outputs: list[MidnightUnshieldedUtxoDto] | Unset = UNSET
        if _spent_outputs is not UNSET:
            spent_outputs = []
            for spent_outputs_item_data in _spent_outputs:
                spent_outputs_item = MidnightUnshieldedUtxoDto.from_dict(spent_outputs_item_data)

                spent_outputs.append(spent_outputs_item)

        midnight_transaction_utxos_dto = cls(
            tx_hash=tx_hash,
            created_outputs=created_outputs,
            spent_outputs=spent_outputs,
        )

        midnight_transaction_utxos_dto.additional_properties = d
        return midnight_transaction_utxos_dto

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
