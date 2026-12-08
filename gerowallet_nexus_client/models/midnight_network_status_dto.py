from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.midnight_min_client_version import MidnightMinClientVersion
    from ..models.midnight_status_tip import MidnightStatusTip


T = TypeVar("T", bound="MidnightNetworkStatusDto")


@_attrs_define
class MidnightNetworkStatusDto:
    """Midnight network status for wallets: write gate, ledger, indexer tip and minimum client builds.

    Attributes:
        network (str | Unset): Network slug Example: midnight-mainnet.
        writes_open (bool | Unset): Whether the write routes (tx/build-unshielded, tx/submit, tx/prove-and-submit,
            tx/submit-proven, dust/build-night-registration, dust/submit-night-registration) accept this caller now
        reason (None | str | Unset): Why writes are closed, the same value as the 501's reason (NETWORK_UPGRADING; more
            values may be added); null while writes are open Example: NETWORK_UPGRADING.
        message (None | str | Unset): A sentence a wallet can show while writes are closed; null while they are open
        ledger (int | None | Unset): The ledger Nexus builds, proves and submits this network's transactions with (8 or
            9); null when it could not be read Example: 9.
        protocol_version (int | None | Unset): The chain's protocol version at tip, as the indexer Nexus reads reports
            it; it lags ledger while that indexer is behind a ledger upgrade Example: 2001100.
        tip (MidnightStatusTip | Unset): The last tip read from the indexer Nexus reads
        settled (bool | Unset): True when that tip is at most 30 seconds old: the indexer Nexus reads is current. False
            while it is behind the chain or unreadable (the same rule as the DUST reads' settled)
        min_client_version (MidnightMinClientVersion | Unset): The oldest wallet build per platform that may write; null
            fields mean no minimum
    """

    network: str | Unset = UNSET
    writes_open: bool | Unset = UNSET
    reason: None | str | Unset = UNSET
    message: None | str | Unset = UNSET
    ledger: int | None | Unset = UNSET
    protocol_version: int | None | Unset = UNSET
    tip: MidnightStatusTip | Unset = UNSET
    settled: bool | Unset = UNSET
    min_client_version: MidnightMinClientVersion | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network = self.network

        writes_open = self.writes_open

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        ledger: int | None | Unset
        if isinstance(self.ledger, Unset):
            ledger = UNSET
        else:
            ledger = self.ledger

        protocol_version: int | None | Unset
        if isinstance(self.protocol_version, Unset):
            protocol_version = UNSET
        else:
            protocol_version = self.protocol_version

        tip: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tip, Unset):
            tip = self.tip.to_dict()

        settled = self.settled

        min_client_version: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_client_version, Unset):
            min_client_version = self.min_client_version.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network is not UNSET:
            field_dict["network"] = network
        if writes_open is not UNSET:
            field_dict["writesOpen"] = writes_open
        if reason is not UNSET:
            field_dict["reason"] = reason
        if message is not UNSET:
            field_dict["message"] = message
        if ledger is not UNSET:
            field_dict["ledger"] = ledger
        if protocol_version is not UNSET:
            field_dict["protocolVersion"] = protocol_version
        if tip is not UNSET:
            field_dict["tip"] = tip
        if settled is not UNSET:
            field_dict["settled"] = settled
        if min_client_version is not UNSET:
            field_dict["minClientVersion"] = min_client_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.midnight_min_client_version import MidnightMinClientVersion
        from ..models.midnight_status_tip import MidnightStatusTip

        d = dict(src_dict)
        network = d.pop("network", UNSET)

        writes_open = d.pop("writesOpen", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        def _parse_ledger(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ledger = _parse_ledger(d.pop("ledger", UNSET))

        def _parse_protocol_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        protocol_version = _parse_protocol_version(d.pop("protocolVersion", UNSET))

        _tip = d.pop("tip", UNSET)
        tip: MidnightStatusTip | Unset
        if isinstance(_tip, Unset):
            tip = UNSET
        else:
            tip = MidnightStatusTip.from_dict(_tip)

        settled = d.pop("settled", UNSET)

        _min_client_version = d.pop("minClientVersion", UNSET)
        min_client_version: MidnightMinClientVersion | Unset
        if isinstance(_min_client_version, Unset):
            min_client_version = UNSET
        else:
            min_client_version = MidnightMinClientVersion.from_dict(_min_client_version)

        midnight_network_status_dto = cls(
            network=network,
            writes_open=writes_open,
            reason=reason,
            message=message,
            ledger=ledger,
            protocol_version=protocol_version,
            tip=tip,
            settled=settled,
            min_client_version=min_client_version,
        )

        midnight_network_status_dto.additional_properties = d
        return midnight_network_status_dto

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
