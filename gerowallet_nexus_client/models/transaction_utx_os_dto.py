from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.utxo_dto import UtxoDto


T = TypeVar("T", bound="TransactionUTXOsDto")


@_attrs_define
class TransactionUTXOsDto:
    """
    Attributes:
        hash_ (str | Unset):
        inputs (list[UtxoDto] | Unset): UTxOs spent by this transaction.
        reference_inputs (list[UtxoDto] | Unset): Reference inputs (CIP-31) — read, not spent. Null when the serving
            provider does not report them; empty when the transaction has none.
        collateral_inputs (list[UtxoDto] | Unset): Collateral inputs, consumed only on phase-2 validation failure. Null
            when the serving provider does not report them; empty when the transaction has none.
        outputs (list[UtxoDto] | Unset): UTxOs produced by this transaction, ordered by output_index.
    """

    hash_: str | Unset = UNSET
    inputs: list[UtxoDto] | Unset = UNSET
    reference_inputs: list[UtxoDto] | Unset = UNSET
    collateral_inputs: list[UtxoDto] | Unset = UNSET
    outputs: list[UtxoDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        reference_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reference_inputs, Unset):
            reference_inputs = []
            for reference_inputs_item_data in self.reference_inputs:
                reference_inputs_item = reference_inputs_item_data.to_dict()
                reference_inputs.append(reference_inputs_item)

        collateral_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.collateral_inputs, Unset):
            collateral_inputs = []
            for collateral_inputs_item_data in self.collateral_inputs:
                collateral_inputs_item = collateral_inputs_item_data.to_dict()
                collateral_inputs.append(collateral_inputs_item)

        outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = []
            for outputs_item_data in self.outputs:
                outputs_item = outputs_item_data.to_dict()
                outputs.append(outputs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if reference_inputs is not UNSET:
            field_dict["reference_inputs"] = reference_inputs
        if collateral_inputs is not UNSET:
            field_dict["collateral_inputs"] = collateral_inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.utxo_dto import UtxoDto

        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[UtxoDto] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = UtxoDto.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _reference_inputs = d.pop("reference_inputs", UNSET)
        reference_inputs: list[UtxoDto] | Unset = UNSET
        if _reference_inputs is not UNSET:
            reference_inputs = []
            for reference_inputs_item_data in _reference_inputs:
                reference_inputs_item = UtxoDto.from_dict(reference_inputs_item_data)

                reference_inputs.append(reference_inputs_item)

        _collateral_inputs = d.pop("collateral_inputs", UNSET)
        collateral_inputs: list[UtxoDto] | Unset = UNSET
        if _collateral_inputs is not UNSET:
            collateral_inputs = []
            for collateral_inputs_item_data in _collateral_inputs:
                collateral_inputs_item = UtxoDto.from_dict(collateral_inputs_item_data)

                collateral_inputs.append(collateral_inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[UtxoDto] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = UtxoDto.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        transaction_utx_os_dto = cls(
            hash_=hash_,
            inputs=inputs,
            reference_inputs=reference_inputs,
            collateral_inputs=collateral_inputs,
            outputs=outputs,
        )

        transaction_utx_os_dto.additional_properties = d
        return transaction_utx_os_dto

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
