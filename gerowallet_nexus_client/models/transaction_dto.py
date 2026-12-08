from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        tx_hash (str | Unset):
        block_hash (str | Unset):
        block_height (int | Unset):
        absolute_slot (int | Unset):
        tx_timestamp (int | Unset):
        tx_size (int | Unset):
        total_output (str | Unset):
        fee (str | Unset):
        deposit (str | Unset):
        invalid_before (str | Unset):
        invalid_after (str | Unset):
        valid_contract (bool | Unset):
        index (int | Unset):
        reference_inputs (list[TxIO] | Unset):
        collateral_inputs (list[TxIO] | Unset):
        inputs (list[TxIO] | Unset):
        outputs (list[TxIO] | Unset):
        withdrawals (list[TxWithdrawal] | Unset):
        assets_minted (list[Asset] | Unset):
        metadata (Any | Unset):
        certificates (list[TxCertificate] | Unset):
        native_scripts (list[TxNativeScript] | Unset):
        plutus_contracts (list[TxPlutusContract] | Unset):
        block_epoch (int | Unset):
    """

    tx_hash: str | Unset = UNSET
    block_hash: str | Unset = UNSET
    block_height: int | Unset = UNSET
    absolute_slot: int | Unset = UNSET
    tx_timestamp: int | Unset = UNSET
    tx_size: int | Unset = UNSET
    total_output: str | Unset = UNSET
    fee: str | Unset = UNSET
    deposit: str | Unset = UNSET
    invalid_before: str | Unset = UNSET
    invalid_after: str | Unset = UNSET
    valid_contract: bool | Unset = UNSET
    index: int | Unset = UNSET
    reference_inputs: list[TxIO] | Unset = UNSET
    collateral_inputs: list[TxIO] | Unset = UNSET
    inputs: list[TxIO] | Unset = UNSET
    outputs: list[TxIO] | Unset = UNSET
    withdrawals: list[TxWithdrawal] | Unset = UNSET
    assets_minted: list[Asset] | Unset = UNSET
    metadata: Any | Unset = UNSET
    certificates: list[TxCertificate] | Unset = UNSET
    native_scripts: list[TxNativeScript] | Unset = UNSET
    plutus_contracts: list[TxPlutusContract] | Unset = UNSET
    block_epoch: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        block_hash = self.block_hash

        block_height = self.block_height

        absolute_slot = self.absolute_slot

        tx_timestamp = self.tx_timestamp

        tx_size = self.tx_size

        total_output = self.total_output

        fee = self.fee

        deposit = self.deposit

        invalid_before = self.invalid_before

        invalid_after = self.invalid_after

        valid_contract = self.valid_contract

        index = self.index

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

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = []
            for outputs_item_data in self.outputs:
                outputs_item = outputs_item_data.to_dict()
                outputs.append(outputs_item)

        withdrawals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withdrawals, Unset):
            withdrawals = []
            for withdrawals_item_data in self.withdrawals:
                withdrawals_item = withdrawals_item_data.to_dict()
                withdrawals.append(withdrawals_item)

        assets_minted: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets_minted, Unset):
            assets_minted = []
            for assets_minted_item_data in self.assets_minted:
                assets_minted_item = assets_minted_item_data.to_dict()
                assets_minted.append(assets_minted_item)

        metadata = self.metadata

        certificates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.certificates, Unset):
            certificates = []
            for certificates_item_data in self.certificates:
                certificates_item = certificates_item_data.to_dict()
                certificates.append(certificates_item)

        native_scripts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.native_scripts, Unset):
            native_scripts = []
            for native_scripts_item_data in self.native_scripts:
                native_scripts_item = native_scripts_item_data.to_dict()
                native_scripts.append(native_scripts_item)

        plutus_contracts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plutus_contracts, Unset):
            plutus_contracts = []
            for plutus_contracts_item_data in self.plutus_contracts:
                plutus_contracts_item = plutus_contracts_item_data.to_dict()
                plutus_contracts.append(plutus_contracts_item)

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
        tx_hash = d.pop("txHash", UNSET)

        block_hash = d.pop("block_hash", UNSET)

        block_height = d.pop("block_height", UNSET)

        absolute_slot = d.pop("absolute_slot", UNSET)

        tx_timestamp = d.pop("txTimestamp", UNSET)

        tx_size = d.pop("txSize", UNSET)

        total_output = d.pop("total_output", UNSET)

        fee = d.pop("fee", UNSET)

        deposit = d.pop("deposit", UNSET)

        invalid_before = d.pop("invalid_before", UNSET)

        invalid_after = d.pop("invalid_after", UNSET)

        valid_contract = d.pop("valid_contract", UNSET)

        index = d.pop("index", UNSET)

        _reference_inputs = d.pop("reference_inputs", UNSET)
        reference_inputs: list[TxIO] | Unset = UNSET
        if _reference_inputs is not UNSET:
            reference_inputs = []
            for reference_inputs_item_data in _reference_inputs:
                reference_inputs_item = TxIO.from_dict(reference_inputs_item_data)

                reference_inputs.append(reference_inputs_item)

        _collateral_inputs = d.pop("collateral_inputs", UNSET)
        collateral_inputs: list[TxIO] | Unset = UNSET
        if _collateral_inputs is not UNSET:
            collateral_inputs = []
            for collateral_inputs_item_data in _collateral_inputs:
                collateral_inputs_item = TxIO.from_dict(collateral_inputs_item_data)

                collateral_inputs.append(collateral_inputs_item)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[TxIO] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = TxIO.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[TxIO] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = TxIO.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        _withdrawals = d.pop("withdrawals", UNSET)
        withdrawals: list[TxWithdrawal] | Unset = UNSET
        if _withdrawals is not UNSET:
            withdrawals = []
            for withdrawals_item_data in _withdrawals:
                withdrawals_item = TxWithdrawal.from_dict(withdrawals_item_data)

                withdrawals.append(withdrawals_item)

        _assets_minted = d.pop("assets_minted", UNSET)
        assets_minted: list[Asset] | Unset = UNSET
        if _assets_minted is not UNSET:
            assets_minted = []
            for assets_minted_item_data in _assets_minted:
                assets_minted_item = Asset.from_dict(assets_minted_item_data)

                assets_minted.append(assets_minted_item)

        metadata = d.pop("metadata", UNSET)

        _certificates = d.pop("certificates", UNSET)
        certificates: list[TxCertificate] | Unset = UNSET
        if _certificates is not UNSET:
            certificates = []
            for certificates_item_data in _certificates:
                certificates_item = TxCertificate.from_dict(certificates_item_data)

                certificates.append(certificates_item)

        _native_scripts = d.pop("native_scripts", UNSET)
        native_scripts: list[TxNativeScript] | Unset = UNSET
        if _native_scripts is not UNSET:
            native_scripts = []
            for native_scripts_item_data in _native_scripts:
                native_scripts_item = TxNativeScript.from_dict(native_scripts_item_data)

                native_scripts.append(native_scripts_item)

        _plutus_contracts = d.pop("plutus_contracts", UNSET)
        plutus_contracts: list[TxPlutusContract] | Unset = UNSET
        if _plutus_contracts is not UNSET:
            plutus_contracts = []
            for plutus_contracts_item_data in _plutus_contracts:
                plutus_contracts_item = TxPlutusContract.from_dict(plutus_contracts_item_data)

                plutus_contracts.append(plutus_contracts_item)

        block_epoch = d.pop("block_epoch", UNSET)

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
