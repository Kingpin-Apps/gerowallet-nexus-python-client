from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_d_rep_registration_tx_request_network import BuildDRepRegistrationTxRequestNetwork
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_input_request import TxInputRequest


T = TypeVar("T", bound="BuildDRepRegistrationTxRequest")


@_attrs_define
class BuildDRepRegistrationTxRequest:
    """
    Attributes:
        drep_credential_hash (str):
        change_address (str):
        script_credential (bool | Unset):
        anchor_url (str | Unset):
        anchor_data_hash (str | Unset):
        deregister (bool | Unset):
        utxos (list[TxInputRequest] | Unset):
        sender_address (str | Unset):
        network (BuildDRepRegistrationTxRequestNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network returns 400 Network
            Mismatch.
        ttl (int | Unset):
    """

    drep_credential_hash: str
    change_address: str
    script_credential: bool | Unset = UNSET
    anchor_url: str | Unset = UNSET
    anchor_data_hash: str | Unset = UNSET
    deregister: bool | Unset = UNSET
    utxos: list[TxInputRequest] | Unset = UNSET
    sender_address: str | Unset = UNSET
    network: BuildDRepRegistrationTxRequestNetwork | Unset = UNSET
    ttl: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_credential_hash = self.drep_credential_hash

        change_address = self.change_address

        script_credential = self.script_credential

        anchor_url = self.anchor_url

        anchor_data_hash = self.anchor_data_hash

        deregister = self.deregister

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "drepCredentialHash": drep_credential_hash,
                "changeAddress": change_address,
            }
        )
        if script_credential is not UNSET:
            field_dict["scriptCredential"] = script_credential
        if anchor_url is not UNSET:
            field_dict["anchorUrl"] = anchor_url
        if anchor_data_hash is not UNSET:
            field_dict["anchorDataHash"] = anchor_data_hash
        if deregister is not UNSET:
            field_dict["deregister"] = deregister
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if network is not UNSET:
            field_dict["network"] = network
        if ttl is not UNSET:
            field_dict["ttl"] = ttl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_input_request import TxInputRequest

        d = dict(src_dict)
        drep_credential_hash = d.pop("drepCredentialHash")

        change_address = d.pop("changeAddress")

        script_credential = d.pop("scriptCredential", UNSET)

        anchor_url = d.pop("anchorUrl", UNSET)

        anchor_data_hash = d.pop("anchorDataHash", UNSET)

        deregister = d.pop("deregister", UNSET)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[TxInputRequest] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = TxInputRequest.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        sender_address = d.pop("senderAddress", UNSET)

        _network = d.pop("network", UNSET)
        network: BuildDRepRegistrationTxRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = BuildDRepRegistrationTxRequestNetwork(_network)

        ttl = d.pop("ttl", UNSET)

        build_d_rep_registration_tx_request = cls(
            drep_credential_hash=drep_credential_hash,
            change_address=change_address,
            script_credential=script_credential,
            anchor_url=anchor_url,
            anchor_data_hash=anchor_data_hash,
            deregister=deregister,
            utxos=utxos,
            sender_address=sender_address,
            network=network,
            ttl=ttl,
        )

        build_d_rep_registration_tx_request.additional_properties = d
        return build_d_rep_registration_tx_request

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
