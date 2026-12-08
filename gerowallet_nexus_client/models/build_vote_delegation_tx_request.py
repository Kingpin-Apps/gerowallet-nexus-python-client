from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_vote_delegation_tx_request_network import BuildVoteDelegationTxRequestNetwork
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_input_request import TxInputRequest


T = TypeVar("T", bound="BuildVoteDelegationTxRequest")


@_attrs_define
class BuildVoteDelegationTxRequest:
    """
    Attributes:
        stake_address (str):
        drep_id (str):
        change_address (str):
        pool_id (str | Unset):
        utxos (list[TxInputRequest] | Unset):
        sender_address (str | Unset):
        network (BuildVoteDelegationTxRequestNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`)
            or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the network is taken from
            the API key. A value that disagrees with the key's own network returns 400 Network Mismatch.
        include_stake_registration (bool | Unset):
        compensation_basis_points (int | Unset):
        certificate_encoding (str | Unset):
        ttl (int | Unset):
    """

    stake_address: str
    drep_id: str
    change_address: str
    pool_id: str | Unset = UNSET
    utxos: list[TxInputRequest] | Unset = UNSET
    sender_address: str | Unset = UNSET
    network: BuildVoteDelegationTxRequestNetwork | Unset = UNSET
    include_stake_registration: bool | Unset = UNSET
    compensation_basis_points: int | Unset = UNSET
    certificate_encoding: str | Unset = UNSET
    ttl: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        drep_id = self.drep_id

        change_address = self.change_address

        pool_id = self.pool_id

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

        include_stake_registration = self.include_stake_registration

        compensation_basis_points = self.compensation_basis_points

        certificate_encoding = self.certificate_encoding

        ttl = self.ttl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stakeAddress": stake_address,
                "drepId": drep_id,
                "changeAddress": change_address,
            }
        )
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if network is not UNSET:
            field_dict["network"] = network
        if include_stake_registration is not UNSET:
            field_dict["includeStakeRegistration"] = include_stake_registration
        if compensation_basis_points is not UNSET:
            field_dict["compensationBasisPoints"] = compensation_basis_points
        if certificate_encoding is not UNSET:
            field_dict["certificateEncoding"] = certificate_encoding
        if ttl is not UNSET:
            field_dict["ttl"] = ttl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_input_request import TxInputRequest

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress")

        drep_id = d.pop("drepId")

        change_address = d.pop("changeAddress")

        pool_id = d.pop("poolId", UNSET)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[TxInputRequest] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = TxInputRequest.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        sender_address = d.pop("senderAddress", UNSET)

        _network = d.pop("network", UNSET)
        network: BuildVoteDelegationTxRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = BuildVoteDelegationTxRequestNetwork(_network)

        include_stake_registration = d.pop("includeStakeRegistration", UNSET)

        compensation_basis_points = d.pop("compensationBasisPoints", UNSET)

        certificate_encoding = d.pop("certificateEncoding", UNSET)

        ttl = d.pop("ttl", UNSET)

        build_vote_delegation_tx_request = cls(
            stake_address=stake_address,
            drep_id=drep_id,
            change_address=change_address,
            pool_id=pool_id,
            utxos=utxos,
            sender_address=sender_address,
            network=network,
            include_stake_registration=include_stake_registration,
            compensation_basis_points=compensation_basis_points,
            certificate_encoding=certificate_encoding,
            ttl=ttl,
        )

        build_vote_delegation_tx_request.additional_properties = d
        return build_vote_delegation_tx_request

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
