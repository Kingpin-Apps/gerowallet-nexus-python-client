from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_delegation_tx_request_network import BuildDelegationTxRequestNetwork
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_input_request import TxInputRequest


T = TypeVar("T", bound="BuildDelegationTxRequest")


@_attrs_define
class BuildDelegationTxRequest:
    """
    Attributes:
        stake_address (str):
        pool_id (str):
        change_address (str):
        utxos (list[TxInputRequest] | None | Unset):
        sender_address (None | str | Unset):
        network (BuildDelegationTxRequestNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`) or
            its kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the network is taken from
            the API key. A value that disagrees with the key's own network returns 400 Network Mismatch.
        include_stake_registration (bool | None | Unset):
        ttl (int | None | Unset):
    """

    stake_address: str
    pool_id: str
    change_address: str
    utxos: list[TxInputRequest] | None | Unset = UNSET
    sender_address: None | str | Unset = UNSET
    network: BuildDelegationTxRequestNetwork | Unset = UNSET
    include_stake_registration: bool | None | Unset = UNSET
    ttl: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        pool_id = self.pool_id

        change_address = self.change_address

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

        include_stake_registration: bool | None | Unset
        if isinstance(self.include_stake_registration, Unset):
            include_stake_registration = UNSET
        else:
            include_stake_registration = self.include_stake_registration

        ttl: int | None | Unset
        if isinstance(self.ttl, Unset):
            ttl = UNSET
        else:
            ttl = self.ttl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stakeAddress": stake_address,
                "poolId": pool_id,
                "changeAddress": change_address,
            }
        )
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if network is not UNSET:
            field_dict["network"] = network
        if include_stake_registration is not UNSET:
            field_dict["includeStakeRegistration"] = include_stake_registration
        if ttl is not UNSET:
            field_dict["ttl"] = ttl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_input_request import TxInputRequest

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress")

        pool_id = d.pop("poolId")

        change_address = d.pop("changeAddress")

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
        network: BuildDelegationTxRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = BuildDelegationTxRequestNetwork(_network)

        def _parse_include_stake_registration(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_stake_registration = _parse_include_stake_registration(d.pop("includeStakeRegistration", UNSET))

        def _parse_ttl(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl = _parse_ttl(d.pop("ttl", UNSET))

        build_delegation_tx_request = cls(
            stake_address=stake_address,
            pool_id=pool_id,
            change_address=change_address,
            utxos=utxos,
            sender_address=sender_address,
            network=network,
            include_stake_registration=include_stake_registration,
            ttl=ttl,
        )

        build_delegation_tx_request.additional_properties = d
        return build_delegation_tx_request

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
