from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        script_credential (bool | None | Unset):
        anchor_url (None | str | Unset):
        anchor_data_hash (None | str | Unset):
        deregister (bool | None | Unset):
        utxos (list[TxInputRequest] | None | Unset):
        sender_address (None | str | Unset):
        network (BuildDRepRegistrationTxRequestNetwork | Unset): Accepts either the value listed here
            (`CARDANO_MAINNET`) or its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the
            network is taken from the API key. A value that disagrees with the key's own network returns 400 Network
            Mismatch.
        ttl (int | None | Unset):
    """

    drep_credential_hash: str
    change_address: str
    script_credential: bool | None | Unset = UNSET
    anchor_url: None | str | Unset = UNSET
    anchor_data_hash: None | str | Unset = UNSET
    deregister: bool | None | Unset = UNSET
    utxos: list[TxInputRequest] | None | Unset = UNSET
    sender_address: None | str | Unset = UNSET
    network: BuildDRepRegistrationTxRequestNetwork | Unset = UNSET
    ttl: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_credential_hash = self.drep_credential_hash

        change_address = self.change_address

        script_credential: bool | None | Unset
        if isinstance(self.script_credential, Unset):
            script_credential = UNSET
        else:
            script_credential = self.script_credential

        anchor_url: None | str | Unset
        if isinstance(self.anchor_url, Unset):
            anchor_url = UNSET
        else:
            anchor_url = self.anchor_url

        anchor_data_hash: None | str | Unset
        if isinstance(self.anchor_data_hash, Unset):
            anchor_data_hash = UNSET
        else:
            anchor_data_hash = self.anchor_data_hash

        deregister: bool | None | Unset
        if isinstance(self.deregister, Unset):
            deregister = UNSET
        else:
            deregister = self.deregister

        utxos: list[dict[str, Any]] | None | Unset
        if isinstance(self.utxos, Unset):
            utxos = UNSET
        elif isinstance(self.utxos, list):
            utxos = []
            for utxos_type_0_item_data in self.utxos:
                utxos_type_0_item = utxos_type_0_item_data.to_dict()
                utxos.append(utxos_type_0_item)

        else:
            utxos = self.utxos

        sender_address: None | str | Unset
        if isinstance(self.sender_address, Unset):
            sender_address = UNSET
        else:
            sender_address = self.sender_address

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.value

        ttl: int | None | Unset
        if isinstance(self.ttl, Unset):
            ttl = UNSET
        else:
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

        def _parse_script_credential(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        script_credential = _parse_script_credential(d.pop("scriptCredential", UNSET))

        def _parse_anchor_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anchor_url = _parse_anchor_url(d.pop("anchorUrl", UNSET))

        def _parse_anchor_data_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anchor_data_hash = _parse_anchor_data_hash(d.pop("anchorDataHash", UNSET))

        def _parse_deregister(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deregister = _parse_deregister(d.pop("deregister", UNSET))

        def _parse_utxos(data: object) -> list[TxInputRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                utxos_type_0 = []
                _utxos_type_0 = data
                for utxos_type_0_item_data in _utxos_type_0:
                    utxos_type_0_item = TxInputRequest.from_dict(utxos_type_0_item_data)

                    utxos_type_0.append(utxos_type_0_item)

                return utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TxInputRequest] | None | Unset, data)

        utxos = _parse_utxos(d.pop("utxos", UNSET))

        def _parse_sender_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_address = _parse_sender_address(d.pop("senderAddress", UNSET))

        _network = d.pop("network", UNSET)
        network: BuildDRepRegistrationTxRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = BuildDRepRegistrationTxRequestNetwork(_network)

        def _parse_ttl(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl = _parse_ttl(d.pop("ttl", UNSET))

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
