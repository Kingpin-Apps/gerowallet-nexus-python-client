from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_amount_dto import AssetAmountDto
    from ..models.utxo_dto import UtxoDto


T = TypeVar("T", bound="TransactionHistoryItemDto")


@_attrs_define
class TransactionHistoryItemDto:
    """
    Attributes:
        fee (str | Unset):
        deposit (str | Unset):
        inputs (list[UtxoDto] | Unset):
        outputs (list[UtxoDto] | Unset):
        metadata (Any | Unset):
        tx_hash (str | Unset):
        tx_timestamp (int | Unset):
        block_epoch (int | Unset):
        tx_size (int | Unset):
        block_hash (str | Unset):
        block_height (int | Unset):
        total_output (str | Unset):
        sent_amount (str | Unset):
        received_amount (str | Unset):
        sent_assets (list[AssetAmountDto] | Unset):
        received_assets (list[AssetAmountDto] | Unset):
    """

    fee: str | Unset = UNSET
    deposit: str | Unset = UNSET
    inputs: list[UtxoDto] | Unset = UNSET
    outputs: list[UtxoDto] | Unset = UNSET
    metadata: Any | Unset = UNSET
    tx_hash: str | Unset = UNSET
    tx_timestamp: int | Unset = UNSET
    block_epoch: int | Unset = UNSET
    tx_size: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    block_height: int | Unset = UNSET
    total_output: str | Unset = UNSET
    sent_amount: str | Unset = UNSET
    received_amount: str | Unset = UNSET
    sent_assets: list[AssetAmountDto] | Unset = UNSET
    received_assets: list[AssetAmountDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fee = self.fee

        deposit = self.deposit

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

        metadata = self.metadata

        tx_hash = self.tx_hash

        tx_timestamp = self.tx_timestamp

        block_epoch = self.block_epoch

        tx_size = self.tx_size

        block_hash = self.block_hash

        block_height = self.block_height

        total_output = self.total_output

        sent_amount = self.sent_amount

        received_amount = self.received_amount

        sent_assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sent_assets, Unset):
            sent_assets = []
            for sent_assets_item_data in self.sent_assets:
                sent_assets_item = sent_assets_item_data.to_dict()
                sent_assets.append(sent_assets_item)

        received_assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.received_assets, Unset):
            received_assets = []
            for received_assets_item_data in self.received_assets:
                received_assets_item = received_assets_item_data.to_dict()
                received_assets.append(received_assets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fee is not UNSET:
            field_dict["fee"] = fee
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if tx_timestamp is not UNSET:
            field_dict["txTimestamp"] = tx_timestamp
        if block_epoch is not UNSET:
            field_dict["block_epoch"] = block_epoch
        if tx_size is not UNSET:
            field_dict["txSize"] = tx_size
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if block_height is not UNSET:
            field_dict["block_height"] = block_height
        if total_output is not UNSET:
            field_dict["total_output"] = total_output
        if sent_amount is not UNSET:
            field_dict["sent_amount"] = sent_amount
        if received_amount is not UNSET:
            field_dict["received_amount"] = received_amount
        if sent_assets is not UNSET:
            field_dict["sent_assets"] = sent_assets
        if received_assets is not UNSET:
            field_dict["received_assets"] = received_assets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_amount_dto import AssetAmountDto
        from ..models.utxo_dto import UtxoDto

        d = dict(src_dict)
        fee = d.pop("fee", UNSET)

        deposit = d.pop("deposit", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[UtxoDto] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = UtxoDto.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[UtxoDto] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = UtxoDto.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        metadata = d.pop("metadata", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        tx_timestamp = d.pop("txTimestamp", UNSET)

        block_epoch = d.pop("block_epoch", UNSET)

        tx_size = d.pop("txSize", UNSET)

        block_hash = d.pop("block_hash", UNSET)

        block_height = d.pop("block_height", UNSET)

        total_output = d.pop("total_output", UNSET)

        sent_amount = d.pop("sent_amount", UNSET)

        received_amount = d.pop("received_amount", UNSET)

        _sent_assets = d.pop("sent_assets", UNSET)
        sent_assets: list[AssetAmountDto] | Unset = UNSET
        if _sent_assets is not UNSET:
            sent_assets = []
            for sent_assets_item_data in _sent_assets:
                sent_assets_item = AssetAmountDto.from_dict(sent_assets_item_data)

                sent_assets.append(sent_assets_item)

        _received_assets = d.pop("received_assets", UNSET)
        received_assets: list[AssetAmountDto] | Unset = UNSET
        if _received_assets is not UNSET:
            received_assets = []
            for received_assets_item_data in _received_assets:
                received_assets_item = AssetAmountDto.from_dict(received_assets_item_data)

                received_assets.append(received_assets_item)

        transaction_history_item_dto = cls(
            fee=fee,
            deposit=deposit,
            inputs=inputs,
            outputs=outputs,
            metadata=metadata,
            tx_hash=tx_hash,
            tx_timestamp=tx_timestamp,
            block_epoch=block_epoch,
            tx_size=tx_size,
            block_hash=block_hash,
            block_height=block_height,
            total_output=total_output,
            sent_amount=sent_amount,
            received_amount=received_amount,
            sent_assets=sent_assets,
            received_assets=received_assets,
        )

        transaction_history_item_dto.additional_properties = d
        return transaction_history_item_dto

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
