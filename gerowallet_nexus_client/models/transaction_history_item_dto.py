from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        fee (None | str | Unset):
        deposit (None | str | Unset):
        inputs (list[UtxoDto] | None | Unset):
        outputs (list[UtxoDto] | None | Unset):
        metadata (Any | None | Unset):
        tx_hash (None | str | Unset):
        tx_timestamp (int | None | Unset):
        block_epoch (int | None | Unset):
        tx_size (int | None | Unset):
        block_hash (None | str | Unset):
        block_height (int | None | Unset):
        total_output (None | str | Unset):
        sent_amount (None | str | Unset):
        received_amount (None | str | Unset):
        sent_assets (list[AssetAmountDto] | None | Unset):
        received_assets (list[AssetAmountDto] | None | Unset):
    """

    fee: None | str | Unset = UNSET
    deposit: None | str | Unset = UNSET
    inputs: list[UtxoDto] | None | Unset = UNSET
    outputs: list[UtxoDto] | None | Unset = UNSET
    metadata: Any | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    tx_timestamp: int | None | Unset = UNSET
    block_epoch: int | None | Unset = UNSET
    tx_size: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    block_height: int | None | Unset = UNSET
    total_output: None | str | Unset = UNSET
    sent_amount: None | str | Unset = UNSET
    received_amount: None | str | Unset = UNSET
    sent_assets: list[AssetAmountDto] | None | Unset = UNSET
    received_assets: list[AssetAmountDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        metadata: Any | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        else:
            metadata = self.metadata

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        tx_timestamp: int | None | Unset
        if isinstance(self.tx_timestamp, Unset):
            tx_timestamp = UNSET
        else:
            tx_timestamp = self.tx_timestamp

        block_epoch: int | None | Unset
        if isinstance(self.block_epoch, Unset):
            block_epoch = UNSET
        else:
            block_epoch = self.block_epoch

        tx_size: int | None | Unset
        if isinstance(self.tx_size, Unset):
            tx_size = UNSET
        else:
            tx_size = self.tx_size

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

        total_output: None | str | Unset
        if isinstance(self.total_output, Unset):
            total_output = UNSET
        else:
            total_output = self.total_output

        sent_amount: None | str | Unset
        if isinstance(self.sent_amount, Unset):
            sent_amount = UNSET
        else:
            sent_amount = self.sent_amount

        received_amount: None | str | Unset
        if isinstance(self.received_amount, Unset):
            received_amount = UNSET
        else:
            received_amount = self.received_amount

        sent_assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.sent_assets, Unset):
            sent_assets = UNSET
        elif isinstance(self.sent_assets, list):
            sent_assets = []
            for sent_assets_type_0_item_data in self.sent_assets:
                sent_assets_type_0_item = sent_assets_type_0_item_data.to_dict()
                sent_assets.append(sent_assets_type_0_item)

        else:
            sent_assets = self.sent_assets

        received_assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.received_assets, Unset):
            received_assets = UNSET
        elif isinstance(self.received_assets, list):
            received_assets = []
            for received_assets_type_0_item_data in self.received_assets:
                received_assets_type_0_item = received_assets_type_0_item_data.to_dict()
                received_assets.append(received_assets_type_0_item)

        else:
            received_assets = self.received_assets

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

        def _parse_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_tx_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_timestamp = _parse_tx_timestamp(d.pop("txTimestamp", UNSET))

        def _parse_block_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_epoch = _parse_block_epoch(d.pop("block_epoch", UNSET))

        def _parse_tx_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_size = _parse_tx_size(d.pop("txSize", UNSET))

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

        def _parse_total_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_output = _parse_total_output(d.pop("total_output", UNSET))

        def _parse_sent_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sent_amount = _parse_sent_amount(d.pop("sent_amount", UNSET))

        def _parse_received_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        received_amount = _parse_received_amount(d.pop("received_amount", UNSET))

        def _parse_sent_assets(data: object) -> list[AssetAmountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sent_assets_type_0 = []
                _sent_assets_type_0 = data
                for sent_assets_type_0_item_data in _sent_assets_type_0:
                    sent_assets_type_0_item = AssetAmountDto.from_dict(sent_assets_type_0_item_data)

                    sent_assets_type_0.append(sent_assets_type_0_item)

                return sent_assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AssetAmountDto] | None | Unset, data)

        sent_assets = _parse_sent_assets(d.pop("sent_assets", UNSET))

        def _parse_received_assets(data: object) -> list[AssetAmountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                received_assets_type_0 = []
                _received_assets_type_0 = data
                for received_assets_type_0_item_data in _received_assets_type_0:
                    received_assets_type_0_item = AssetAmountDto.from_dict(received_assets_type_0_item_data)

                    received_assets_type_0.append(received_assets_type_0_item)

                return received_assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AssetAmountDto] | None | Unset, data)

        received_assets = _parse_received_assets(d.pop("received_assets", UNSET))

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
