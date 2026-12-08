from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        tx_hash (None | str | Unset):
        created_outputs (list[MidnightUnshieldedUtxoDto] | None | Unset):
        spent_outputs (list[MidnightUnshieldedUtxoDto] | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    created_outputs: list[MidnightUnshieldedUtxoDto] | None | Unset = UNSET
    spent_outputs: list[MidnightUnshieldedUtxoDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        created_outputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.created_outputs, Unset):
            created_outputs = UNSET
        elif isinstance(self.created_outputs, list):
            created_outputs = []
            for created_outputs_type_0_item_data in self.created_outputs:
                created_outputs_type_0_item = created_outputs_type_0_item_data.to_dict()
                created_outputs.append(created_outputs_type_0_item)

        else:
            created_outputs = self.created_outputs

        spent_outputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.spent_outputs, Unset):
            spent_outputs = UNSET
        elif isinstance(self.spent_outputs, list):
            spent_outputs = []
            for spent_outputs_type_0_item_data in self.spent_outputs:
                spent_outputs_type_0_item = spent_outputs_type_0_item_data.to_dict()
                spent_outputs.append(spent_outputs_type_0_item)

        else:
            spent_outputs = self.spent_outputs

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

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("tx_hash", UNSET))

        def _parse_created_outputs(data: object) -> list[MidnightUnshieldedUtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                created_outputs_type_0 = []
                _created_outputs_type_0 = data
                for created_outputs_type_0_item_data in _created_outputs_type_0:
                    created_outputs_type_0_item = MidnightUnshieldedUtxoDto.from_dict(created_outputs_type_0_item_data)

                    created_outputs_type_0.append(created_outputs_type_0_item)

                return created_outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MidnightUnshieldedUtxoDto] | None | Unset, data)

        created_outputs = _parse_created_outputs(d.pop("created_outputs", UNSET))

        def _parse_spent_outputs(data: object) -> list[MidnightUnshieldedUtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                spent_outputs_type_0 = []
                _spent_outputs_type_0 = data
                for spent_outputs_type_0_item_data in _spent_outputs_type_0:
                    spent_outputs_type_0_item = MidnightUnshieldedUtxoDto.from_dict(spent_outputs_type_0_item_data)

                    spent_outputs_type_0.append(spent_outputs_type_0_item)

                return spent_outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MidnightUnshieldedUtxoDto] | None | Unset, data)

        spent_outputs = _parse_spent_outputs(d.pop("spent_outputs", UNSET))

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
