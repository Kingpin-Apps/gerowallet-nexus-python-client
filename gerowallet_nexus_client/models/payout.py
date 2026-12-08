from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Payout")


@_attrs_define
class Payout:
    """One payout to you. Never carries the fee, share or split that produced it.

    Attributes:
        id (int | None | Unset): Payout id. The on-chain transaction carries a message line "Nexus partner payout
            #<id>"; when it pays several payouts it has one such line for each. Example: 42.
        key_id (None | Unset | UUID): The partner key this payout settles.
        status (None | str | Unset): draft, approved, submitted, confirmed, failed or rejected. Example: confirmed.
        owed_lovelace (int | None | Unset): Gross accrued balance this payout covers, in lovelace. Example: 250000000.
        net_lovelace (int | None | Unset): What went on chain, in lovelace: owed minus the network fee, which the
            partner bears. Example: 249800000.
        tx_hash (None | str | Unset): Transaction hash once submitted, null before. Several payouts can share one
            transaction hash.
        created_at (datetime.datetime | None | Unset): When the payout was drafted.
        submitted_at (datetime.datetime | None | Unset): When the transaction was submitted, null before.
        confirmed_at (datetime.datetime | None | Unset): When the transaction confirmed on chain, null before.
    """

    id: int | None | Unset = UNSET
    key_id: None | Unset | UUID = UNSET
    status: None | str | Unset = UNSET
    owed_lovelace: int | None | Unset = UNSET
    net_lovelace: int | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    submitted_at: datetime.datetime | None | Unset = UNSET
    confirmed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        key_id: None | str | Unset
        if isinstance(self.key_id, Unset):
            key_id = UNSET
        elif isinstance(self.key_id, UUID):
            key_id = str(self.key_id)
        else:
            key_id = self.key_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        owed_lovelace: int | None | Unset
        if isinstance(self.owed_lovelace, Unset):
            owed_lovelace = UNSET
        else:
            owed_lovelace = self.owed_lovelace

        net_lovelace: int | None | Unset
        if isinstance(self.net_lovelace, Unset):
            net_lovelace = UNSET
        else:
            net_lovelace = self.net_lovelace

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        submitted_at: None | str | Unset
        if isinstance(self.submitted_at, Unset):
            submitted_at = UNSET
        elif isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        confirmed_at: None | str | Unset
        if isinstance(self.confirmed_at, Unset):
            confirmed_at = UNSET
        elif isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if key_id is not UNSET:
            field_dict["keyId"] = key_id
        if status is not UNSET:
            field_dict["status"] = status
        if owed_lovelace is not UNSET:
            field_dict["owedLovelace"] = owed_lovelace
        if net_lovelace is not UNSET:
            field_dict["netLovelace"] = net_lovelace
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if confirmed_at is not UNSET:
            field_dict["confirmedAt"] = confirmed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_key_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                key_id_type_0 = UUID(data)

                return key_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        key_id = _parse_key_id(d.pop("keyId", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_owed_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        owed_lovelace = _parse_owed_lovelace(d.pop("owedLovelace", UNSET))

        def _parse_net_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        net_lovelace = _parse_net_lovelace(d.pop("netLovelace", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        def _parse_submitted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submitted_at_type_0 = datetime.datetime.fromisoformat(data)

                return submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        submitted_at = _parse_submitted_at(d.pop("submittedAt", UNSET))

        def _parse_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)

                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmedAt", UNSET))

        payout = cls(
            id=id,
            key_id=key_id,
            status=status,
            owed_lovelace=owed_lovelace,
            net_lovelace=net_lovelace,
            tx_hash=tx_hash,
            created_at=created_at,
            submitted_at=submitted_at,
            confirmed_at=confirmed_at,
        )

        payout.additional_properties = d
        return payout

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
