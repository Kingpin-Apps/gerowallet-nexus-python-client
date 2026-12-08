from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_tx_request_network import BuildTxRequestNetwork
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.build_tx_request_metadata import BuildTxRequestMetadata
    from ..models.tx_input_request import TxInputRequest
    from ..models.tx_output_request import TxOutputRequest
    from ..models.tx_withdrawal_request import TxWithdrawalRequest


T = TypeVar("T", bound="BuildTxRequest")


@_attrs_define
class BuildTxRequest:
    """
    Attributes:
        outputs (list[TxOutputRequest]):
        change_address (str):
        utxos (list[TxInputRequest] | Unset):
        sender_address (str | Unset):
        network (BuildTxRequestNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`) or its kebab-
            case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the network is taken from the API key.
            A value that disagrees with the key's own network returns 400 Network Mismatch.
        ttl (int | Unset):
        metadata (BuildTxRequestMetadata | Unset):
        select_all (bool | Unset):
        withdrawals (list[TxWithdrawalRequest] | Unset):
    """

    outputs: list[TxOutputRequest]
    change_address: str
    utxos: list[TxInputRequest] | Unset = UNSET
    sender_address: str | Unset = UNSET
    network: BuildTxRequestNetwork | Unset = UNSET
    ttl: int | Unset = UNSET
    metadata: BuildTxRequestMetadata | Unset = UNSET
    select_all: bool | Unset = UNSET
    withdrawals: list[TxWithdrawalRequest] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        change_address = self.change_address

        utxos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.utxos, Unset):
            utxos = []
            for utxos_item_data in self.utxos:
                utxos_item = utxos_item_data.to_dict()
                utxos.append(utxos_item)

        sender_address = self.sender_address

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.value

        ttl = self.ttl

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        select_all = self.select_all

        withdrawals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withdrawals, Unset):
            withdrawals = []
            for withdrawals_item_data in self.withdrawals:
                withdrawals_item = withdrawals_item_data.to_dict()
                withdrawals.append(withdrawals_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outputs": outputs,
                "changeAddress": change_address,
            }
        )
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if network is not UNSET:
            field_dict["network"] = network
        if ttl is not UNSET:
            field_dict["ttl"] = ttl
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if select_all is not UNSET:
            field_dict["selectAll"] = select_all
        if withdrawals is not UNSET:
            field_dict["withdrawals"] = withdrawals

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build_tx_request_metadata import BuildTxRequestMetadata
        from ..models.tx_input_request import TxInputRequest
        from ..models.tx_output_request import TxOutputRequest
        from ..models.tx_withdrawal_request import TxWithdrawalRequest

        d = dict(src_dict)
        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = TxOutputRequest.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        change_address = d.pop("changeAddress")

        _utxos = d.pop("utxos", UNSET)
        utxos: list[TxInputRequest] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = TxInputRequest.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        sender_address = d.pop("senderAddress", UNSET)

        _network = d.pop("network", UNSET)
        network: BuildTxRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = BuildTxRequestNetwork(_network)

        ttl = d.pop("ttl", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: BuildTxRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = BuildTxRequestMetadata.from_dict(_metadata)

        select_all = d.pop("selectAll", UNSET)

        _withdrawals = d.pop("withdrawals", UNSET)
        withdrawals: list[TxWithdrawalRequest] | Unset = UNSET
        if _withdrawals is not UNSET:
            withdrawals = []
            for withdrawals_item_data in _withdrawals:
                withdrawals_item = TxWithdrawalRequest.from_dict(withdrawals_item_data)

                withdrawals.append(withdrawals_item)

        build_tx_request = cls(
            outputs=outputs,
            change_address=change_address,
            utxos=utxos,
            sender_address=sender_address,
            network=network,
            ttl=ttl,
            metadata=metadata,
            select_all=select_all,
            withdrawals=withdrawals,
        )

        build_tx_request.additional_properties = d
        return build_tx_request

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
