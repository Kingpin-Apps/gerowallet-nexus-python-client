from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_stake_registration_tx_request_network import BuildStakeRegistrationTxRequestNetwork
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_input_request import TxInputRequest
    from ..models.tx_withdrawal_request import TxWithdrawalRequest


T = TypeVar("T", bound="BuildStakeRegistrationTxRequest")


@_attrs_define
class BuildStakeRegistrationTxRequest:
    """
    Attributes:
        stake_address (str):
        change_address (str):
        utxos (list[TxInputRequest] | Unset):
        sender_address (str | Unset):
        network (BuildStakeRegistrationTxRequestNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network returns 400 Network
            Mismatch.
        deregister (bool | Unset):
        withdrawals (list[TxWithdrawalRequest] | Unset):
        ttl (int | Unset):
    """

    stake_address: str
    change_address: str
    utxos: list[TxInputRequest] | Unset = UNSET
    sender_address: str | Unset = UNSET
    network: BuildStakeRegistrationTxRequestNetwork | Unset = UNSET
    deregister: bool | Unset = UNSET
    withdrawals: list[TxWithdrawalRequest] | Unset = UNSET
    ttl: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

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

        deregister = self.deregister

        withdrawals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withdrawals, Unset):
            withdrawals = []
            for withdrawals_item_data in self.withdrawals:
                withdrawals_item = withdrawals_item_data.to_dict()
                withdrawals.append(withdrawals_item)

        ttl = self.ttl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stakeAddress": stake_address,
                "changeAddress": change_address,
            }
        )
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if network is not UNSET:
            field_dict["network"] = network
        if deregister is not UNSET:
            field_dict["deregister"] = deregister
        if withdrawals is not UNSET:
            field_dict["withdrawals"] = withdrawals
        if ttl is not UNSET:
            field_dict["ttl"] = ttl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_input_request import TxInputRequest
        from ..models.tx_withdrawal_request import TxWithdrawalRequest

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress")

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
        network: BuildStakeRegistrationTxRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = BuildStakeRegistrationTxRequestNetwork(_network)

        deregister = d.pop("deregister", UNSET)

        _withdrawals = d.pop("withdrawals", UNSET)
        withdrawals: list[TxWithdrawalRequest] | Unset = UNSET
        if _withdrawals is not UNSET:
            withdrawals = []
            for withdrawals_item_data in _withdrawals:
                withdrawals_item = TxWithdrawalRequest.from_dict(withdrawals_item_data)

                withdrawals.append(withdrawals_item)

        ttl = d.pop("ttl", UNSET)

        build_stake_registration_tx_request = cls(
            stake_address=stake_address,
            change_address=change_address,
            utxos=utxos,
            sender_address=sender_address,
            network=network,
            deregister=deregister,
            withdrawals=withdrawals,
            ttl=ttl,
        )

        build_stake_registration_tx_request.additional_properties = d
        return build_stake_registration_tx_request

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
