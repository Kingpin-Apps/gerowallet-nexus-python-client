from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        hash_ (None | str | Unset):
        inputs (list[UtxoDto] | None | Unset): UTxOs spent by this transaction.
        reference_inputs (list[UtxoDto] | None | Unset): Reference inputs (CIP-31) — read, not spent. Null when the
            serving provider does not report them; empty when the transaction has none.
        collateral_inputs (list[UtxoDto] | None | Unset): Collateral inputs, consumed only on phase-2 validation
            failure. Null when the serving provider does not report them; empty when the transaction has none.
        outputs (list[UtxoDto] | None | Unset): UTxOs produced by this transaction, ordered by output_index.
    """

    hash_: None | str | Unset = UNSET
    inputs: list[UtxoDto] | None | Unset = UNSET
    reference_inputs: list[UtxoDto] | None | Unset = UNSET
    collateral_inputs: list[UtxoDto] | None | Unset = UNSET
    outputs: list[UtxoDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        inputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, list):
            inputs = []
            for inputs_type_0_item_data in self.inputs:
                inputs_type_0_item = inputs_type_0_item_data.to_dict()
                inputs.append(inputs_type_0_item)

        else:
            inputs = self.inputs

        reference_inputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.reference_inputs, Unset):
            reference_inputs = UNSET
        elif isinstance(self.reference_inputs, list):
            reference_inputs = []
            for reference_inputs_type_0_item_data in self.reference_inputs:
                reference_inputs_type_0_item = reference_inputs_type_0_item_data.to_dict()
                reference_inputs.append(reference_inputs_type_0_item)

        else:
            reference_inputs = self.reference_inputs

        collateral_inputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.collateral_inputs, Unset):
            collateral_inputs = UNSET
        elif isinstance(self.collateral_inputs, list):
            collateral_inputs = []
            for collateral_inputs_type_0_item_data in self.collateral_inputs:
                collateral_inputs_type_0_item = collateral_inputs_type_0_item_data.to_dict()
                collateral_inputs.append(collateral_inputs_type_0_item)

        else:
            collateral_inputs = self.collateral_inputs

        outputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.outputs, Unset):
            outputs = UNSET
        elif isinstance(self.outputs, list):
            outputs = []
            for outputs_type_0_item_data in self.outputs:
                outputs_type_0_item = outputs_type_0_item_data.to_dict()
                outputs.append(outputs_type_0_item)

        else:
            outputs = self.outputs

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

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_inputs(data: object) -> list[UtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inputs_type_0 = []
                _inputs_type_0 = data
                for inputs_type_0_item_data in _inputs_type_0:
                    inputs_type_0_item = UtxoDto.from_dict(inputs_type_0_item_data)

                    inputs_type_0.append(inputs_type_0_item)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UtxoDto] | None | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        def _parse_reference_inputs(data: object) -> list[UtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reference_inputs_type_0 = []
                _reference_inputs_type_0 = data
                for reference_inputs_type_0_item_data in _reference_inputs_type_0:
                    reference_inputs_type_0_item = UtxoDto.from_dict(reference_inputs_type_0_item_data)

                    reference_inputs_type_0.append(reference_inputs_type_0_item)

                return reference_inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UtxoDto] | None | Unset, data)

        reference_inputs = _parse_reference_inputs(d.pop("reference_inputs", UNSET))

        def _parse_collateral_inputs(data: object) -> list[UtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                collateral_inputs_type_0 = []
                _collateral_inputs_type_0 = data
                for collateral_inputs_type_0_item_data in _collateral_inputs_type_0:
                    collateral_inputs_type_0_item = UtxoDto.from_dict(collateral_inputs_type_0_item_data)

                    collateral_inputs_type_0.append(collateral_inputs_type_0_item)

                return collateral_inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UtxoDto] | None | Unset, data)

        collateral_inputs = _parse_collateral_inputs(d.pop("collateral_inputs", UNSET))

        def _parse_outputs(data: object) -> list[UtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                outputs_type_0 = []
                _outputs_type_0 = data
                for outputs_type_0_item_data in _outputs_type_0:
                    outputs_type_0_item = UtxoDto.from_dict(outputs_type_0_item_data)

                    outputs_type_0.append(outputs_type_0_item)

                return outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UtxoDto] | None | Unset, data)

        outputs = _parse_outputs(d.pop("outputs", UNSET))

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
