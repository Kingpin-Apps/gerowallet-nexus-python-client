from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset import Asset
    from ..models.tx_certificate import TxCertificate
    from ..models.tx_io import TxIO
    from ..models.tx_native_script import TxNativeScript
    from ..models.tx_plutus_contract import TxPlutusContract
    from ..models.tx_withdrawal import TxWithdrawal


T = TypeVar("T", bound="TransactionDto")


@_attrs_define
class TransactionDto:
    """
    Attributes:
        tx_hash (None | str | Unset):
        block_hash (None | str | Unset):
        block_height (int | None | Unset):
        absolute_slot (int | None | Unset):
        tx_timestamp (int | None | Unset):
        tx_size (int | None | Unset):
        total_output (None | str | Unset):
        fee (None | str | Unset):
        deposit (None | str | Unset):
        invalid_before (None | str | Unset):
        invalid_after (None | str | Unset):
        valid_contract (bool | None | Unset):
        index (int | None | Unset):
        reference_inputs (list[TxIO] | None | Unset):
        collateral_inputs (list[TxIO] | None | Unset):
        inputs (list[TxIO] | None | Unset):
        outputs (list[TxIO] | None | Unset):
        withdrawals (list[TxWithdrawal] | None | Unset):
        assets_minted (list[Asset] | None | Unset):
        metadata (Any | None | Unset):
        certificates (list[TxCertificate] | None | Unset):
        native_scripts (list[TxNativeScript] | None | Unset):
        plutus_contracts (list[TxPlutusContract] | None | Unset):
        block_epoch (int | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    block_height: int | None | Unset = UNSET
    absolute_slot: int | None | Unset = UNSET
    tx_timestamp: int | None | Unset = UNSET
    tx_size: int | None | Unset = UNSET
    total_output: None | str | Unset = UNSET
    fee: None | str | Unset = UNSET
    deposit: None | str | Unset = UNSET
    invalid_before: None | str | Unset = UNSET
    invalid_after: None | str | Unset = UNSET
    valid_contract: bool | None | Unset = UNSET
    index: int | None | Unset = UNSET
    reference_inputs: list[TxIO] | None | Unset = UNSET
    collateral_inputs: list[TxIO] | None | Unset = UNSET
    inputs: list[TxIO] | None | Unset = UNSET
    outputs: list[TxIO] | None | Unset = UNSET
    withdrawals: list[TxWithdrawal] | None | Unset = UNSET
    assets_minted: list[Asset] | None | Unset = UNSET
    metadata: Any | None | Unset = UNSET
    certificates: list[TxCertificate] | None | Unset = UNSET
    native_scripts: list[TxNativeScript] | None | Unset = UNSET
    plutus_contracts: list[TxPlutusContract] | None | Unset = UNSET
    block_epoch: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        block_height: int | None | Unset
        if isinstance(self.block_height, Unset):
            block_height = UNSET
        else:
            block_height = self.block_height

        absolute_slot: int | None | Unset
        if isinstance(self.absolute_slot, Unset):
            absolute_slot = UNSET
        else:
            absolute_slot = self.absolute_slot

        tx_timestamp: int | None | Unset
        if isinstance(self.tx_timestamp, Unset):
            tx_timestamp = UNSET
        else:
            tx_timestamp = self.tx_timestamp

        tx_size: int | None | Unset
        if isinstance(self.tx_size, Unset):
            tx_size = UNSET
        else:
            tx_size = self.tx_size

        total_output: None | str | Unset
        if isinstance(self.total_output, Unset):
            total_output = UNSET
        else:
            total_output = self.total_output

        fee: None | str | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        else:
            fee = self.fee

        deposit: None | str | Unset
        if isinstance(self.deposit, Unset):
            deposit = UNSET
        else:
            deposit = self.deposit

        invalid_before: None | str | Unset
        if isinstance(self.invalid_before, Unset):
            invalid_before = UNSET
        else:
            invalid_before = self.invalid_before

        invalid_after: None | str | Unset
        if isinstance(self.invalid_after, Unset):
            invalid_after = UNSET
        else:
            invalid_after = self.invalid_after

        valid_contract: bool | None | Unset
        if isinstance(self.valid_contract, Unset):
            valid_contract = UNSET
        else:
            valid_contract = self.valid_contract

        index: int | None | Unset
        if isinstance(self.index, Unset):
            index = UNSET
        else:
            index = self.index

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

        withdrawals: list[dict[str, Any]] | None | Unset
        if isinstance(self.withdrawals, Unset):
            withdrawals = UNSET
        elif isinstance(self.withdrawals, list):
            withdrawals = []
            for withdrawals_type_0_item_data in self.withdrawals:
                withdrawals_type_0_item = withdrawals_type_0_item_data.to_dict()
                withdrawals.append(withdrawals_type_0_item)

        else:
            withdrawals = self.withdrawals

        assets_minted: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets_minted, Unset):
            assets_minted = UNSET
        elif isinstance(self.assets_minted, list):
            assets_minted = []
            for assets_minted_type_0_item_data in self.assets_minted:
                assets_minted_type_0_item = assets_minted_type_0_item_data.to_dict()
                assets_minted.append(assets_minted_type_0_item)

        else:
            assets_minted = self.assets_minted

        metadata: Any | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        else:
            metadata = self.metadata

        certificates: list[dict[str, Any]] | None | Unset
        if isinstance(self.certificates, Unset):
            certificates = UNSET
        elif isinstance(self.certificates, list):
            certificates = []
            for certificates_type_0_item_data in self.certificates:
                certificates_type_0_item = certificates_type_0_item_data.to_dict()
                certificates.append(certificates_type_0_item)

        else:
            certificates = self.certificates

        native_scripts: list[dict[str, Any]] | None | Unset
        if isinstance(self.native_scripts, Unset):
            native_scripts = UNSET
        elif isinstance(self.native_scripts, list):
            native_scripts = []
            for native_scripts_type_0_item_data in self.native_scripts:
                native_scripts_type_0_item = native_scripts_type_0_item_data.to_dict()
                native_scripts.append(native_scripts_type_0_item)

        else:
            native_scripts = self.native_scripts

        plutus_contracts: list[dict[str, Any]] | None | Unset
        if isinstance(self.plutus_contracts, Unset):
            plutus_contracts = UNSET
        elif isinstance(self.plutus_contracts, list):
            plutus_contracts = []
            for plutus_contracts_type_0_item_data in self.plutus_contracts:
                plutus_contracts_type_0_item = plutus_contracts_type_0_item_data.to_dict()
                plutus_contracts.append(plutus_contracts_type_0_item)

        else:
            plutus_contracts = self.plutus_contracts

        block_epoch: int | None | Unset
        if isinstance(self.block_epoch, Unset):
            block_epoch = UNSET
        else:
            block_epoch = self.block_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if block_height is not UNSET:
            field_dict["block_height"] = block_height
        if absolute_slot is not UNSET:
            field_dict["absolute_slot"] = absolute_slot
        if tx_timestamp is not UNSET:
            field_dict["txTimestamp"] = tx_timestamp
        if tx_size is not UNSET:
            field_dict["txSize"] = tx_size
        if total_output is not UNSET:
            field_dict["total_output"] = total_output
        if fee is not UNSET:
            field_dict["fee"] = fee
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if invalid_before is not UNSET:
            field_dict["invalid_before"] = invalid_before
        if invalid_after is not UNSET:
            field_dict["invalid_after"] = invalid_after
        if valid_contract is not UNSET:
            field_dict["valid_contract"] = valid_contract
        if index is not UNSET:
            field_dict["index"] = index
        if reference_inputs is not UNSET:
            field_dict["reference_inputs"] = reference_inputs
        if collateral_inputs is not UNSET:
            field_dict["collateral_inputs"] = collateral_inputs
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs
        if withdrawals is not UNSET:
            field_dict["withdrawals"] = withdrawals
        if assets_minted is not UNSET:
            field_dict["assets_minted"] = assets_minted
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if certificates is not UNSET:
            field_dict["certificates"] = certificates
        if native_scripts is not UNSET:
            field_dict["native_scripts"] = native_scripts
        if plutus_contracts is not UNSET:
            field_dict["plutus_contracts"] = plutus_contracts
        if block_epoch is not UNSET:
            field_dict["block_epoch"] = block_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset import Asset
        from ..models.tx_certificate import TxCertificate
        from ..models.tx_io import TxIO
        from ..models.tx_native_script import TxNativeScript
        from ..models.tx_plutus_contract import TxPlutusContract
        from ..models.tx_withdrawal import TxWithdrawal

        d = dict(src_dict)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("block_hash", UNSET))

        def _parse_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_height = _parse_block_height(d.pop("block_height", UNSET))

        def _parse_absolute_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        absolute_slot = _parse_absolute_slot(d.pop("absolute_slot", UNSET))

        def _parse_tx_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_timestamp = _parse_tx_timestamp(d.pop("txTimestamp", UNSET))

        def _parse_tx_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_size = _parse_tx_size(d.pop("txSize", UNSET))

        def _parse_total_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_output = _parse_total_output(d.pop("total_output", UNSET))

        def _parse_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_deposit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deposit = _parse_deposit(d.pop("deposit", UNSET))

        def _parse_invalid_before(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invalid_before = _parse_invalid_before(d.pop("invalid_before", UNSET))

        def _parse_invalid_after(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invalid_after = _parse_invalid_after(d.pop("invalid_after", UNSET))

        def _parse_valid_contract(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        valid_contract = _parse_valid_contract(d.pop("valid_contract", UNSET))

        def _parse_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        index = _parse_index(d.pop("index", UNSET))

        def _parse_reference_inputs(data: object) -> list[TxIO] | None | Unset:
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
                    reference_inputs_type_0_item = TxIO.from_dict(reference_inputs_type_0_item_data)

                    reference_inputs_type_0.append(reference_inputs_type_0_item)

                return reference_inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxIO] | None | Unset, data)

        reference_inputs = _parse_reference_inputs(d.pop("reference_inputs", UNSET))

        def _parse_collateral_inputs(data: object) -> list[TxIO] | None | Unset:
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
                    collateral_inputs_type_0_item = TxIO.from_dict(collateral_inputs_type_0_item_data)

                    collateral_inputs_type_0.append(collateral_inputs_type_0_item)

                return collateral_inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxIO] | None | Unset, data)

        collateral_inputs = _parse_collateral_inputs(d.pop("collateral_inputs", UNSET))

        def _parse_inputs(data: object) -> list[TxIO] | None | Unset:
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
                    inputs_type_0_item = TxIO.from_dict(inputs_type_0_item_data)

                    inputs_type_0.append(inputs_type_0_item)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxIO] | None | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        def _parse_outputs(data: object) -> list[TxIO] | None | Unset:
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
                    outputs_type_0_item = TxIO.from_dict(outputs_type_0_item_data)

                    outputs_type_0.append(outputs_type_0_item)

                return outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxIO] | None | Unset, data)

        outputs = _parse_outputs(d.pop("outputs", UNSET))

        def _parse_withdrawals(data: object) -> list[TxWithdrawal] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                withdrawals_type_0 = []
                _withdrawals_type_0 = data
                for withdrawals_type_0_item_data in _withdrawals_type_0:
                    withdrawals_type_0_item = TxWithdrawal.from_dict(withdrawals_type_0_item_data)

                    withdrawals_type_0.append(withdrawals_type_0_item)

                return withdrawals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxWithdrawal] | None | Unset, data)

        withdrawals = _parse_withdrawals(d.pop("withdrawals", UNSET))

        def _parse_assets_minted(data: object) -> list[Asset] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_minted_type_0 = []
                _assets_minted_type_0 = data
                for assets_minted_type_0_item_data in _assets_minted_type_0:
                    assets_minted_type_0_item = Asset.from_dict(assets_minted_type_0_item_data)

                    assets_minted_type_0.append(assets_minted_type_0_item)

                return assets_minted_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Asset] | None | Unset, data)

        assets_minted = _parse_assets_minted(d.pop("assets_minted", UNSET))

        def _parse_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_certificates(data: object) -> list[TxCertificate] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                certificates_type_0 = []
                _certificates_type_0 = data
                for certificates_type_0_item_data in _certificates_type_0:
                    certificates_type_0_item = TxCertificate.from_dict(certificates_type_0_item_data)

                    certificates_type_0.append(certificates_type_0_item)

                return certificates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxCertificate] | None | Unset, data)

        certificates = _parse_certificates(d.pop("certificates", UNSET))

        def _parse_native_scripts(data: object) -> list[TxNativeScript] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                native_scripts_type_0 = []
                _native_scripts_type_0 = data
                for native_scripts_type_0_item_data in _native_scripts_type_0:
                    native_scripts_type_0_item = TxNativeScript.from_dict(native_scripts_type_0_item_data)

                    native_scripts_type_0.append(native_scripts_type_0_item)

                return native_scripts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxNativeScript] | None | Unset, data)

        native_scripts = _parse_native_scripts(d.pop("native_scripts", UNSET))

        def _parse_plutus_contracts(data: object) -> list[TxPlutusContract] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                plutus_contracts_type_0 = []
                _plutus_contracts_type_0 = data
                for plutus_contracts_type_0_item_data in _plutus_contracts_type_0:
                    plutus_contracts_type_0_item = TxPlutusContract.from_dict(plutus_contracts_type_0_item_data)

                    plutus_contracts_type_0.append(plutus_contracts_type_0_item)

                return plutus_contracts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxPlutusContract] | None | Unset, data)

        plutus_contracts = _parse_plutus_contracts(d.pop("plutus_contracts", UNSET))

        def _parse_block_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_epoch = _parse_block_epoch(d.pop("block_epoch", UNSET))

        transaction_dto = cls(
            tx_hash=tx_hash,
            block_hash=block_hash,
            block_height=block_height,
            absolute_slot=absolute_slot,
            tx_timestamp=tx_timestamp,
            tx_size=tx_size,
            total_output=total_output,
            fee=fee,
            deposit=deposit,
            invalid_before=invalid_before,
            invalid_after=invalid_after,
            valid_contract=valid_contract,
            index=index,
            reference_inputs=reference_inputs,
            collateral_inputs=collateral_inputs,
            inputs=inputs,
            outputs=outputs,
            withdrawals=withdrawals,
            assets_minted=assets_minted,
            metadata=metadata,
            certificates=certificates,
            native_scripts=native_scripts,
            plutus_contracts=plutus_contracts,
            block_epoch=block_epoch,
        )

        transaction_dto.additional_properties = d
        return transaction_dto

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
