from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Payout")


@_attrs_define
class Payout:
    """One payout to you. Never carries the fee, share or split that produced it.

    Attributes:
        id (int | Unset): Payout id. The on-chain transaction carries a message line "Nexus partner payout #<id>"; when
            it pays several payouts it has one such line for each. Example: 42.
        key_id (UUID | Unset): The partner key this payout settles.
        status (str | Unset): draft, approved, submitted, confirmed, failed or rejected. Example: confirmed.
        owed_lovelace (int | Unset): Gross accrued balance this payout covers, in lovelace. Example: 250000000.
        net_lovelace (int | Unset): What went on chain, in lovelace: owed minus the network fee, which the partner
            bears. Example: 249800000.
        tx_hash (str | Unset): Transaction hash once submitted, null before. Several payouts can share one transaction
            hash.
        created_at (datetime.datetime | Unset): When the payout was drafted.
        submitted_at (datetime.datetime | Unset): When the transaction was submitted, null before.
        confirmed_at (datetime.datetime | Unset): When the transaction confirmed on chain, null before.
    """

    id: int | Unset = UNSET
    key_id: UUID | Unset = UNSET
    status: str | Unset = UNSET
    owed_lovelace: int | Unset = UNSET
    net_lovelace: int | Unset = UNSET
    tx_hash: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    submitted_at: datetime.datetime | Unset = UNSET
    confirmed_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        key_id: str | Unset = UNSET
        if not isinstance(self.key_id, Unset):
            key_id = str(self.key_id)

        status = self.status

        owed_lovelace = self.owed_lovelace

        net_lovelace = self.net_lovelace

        tx_hash = self.tx_hash

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        confirmed_at: str | Unset = UNSET
        if not isinstance(self.confirmed_at, Unset):
            confirmed_at = self.confirmed_at.isoformat()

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
        id = d.pop("id", UNSET)

        _key_id = d.pop("keyId", UNSET)
        key_id: UUID | Unset
        if isinstance(_key_id, Unset):
            key_id = UNSET
        else:
            key_id = UUID(_key_id)

        status = d.pop("status", UNSET)

        owed_lovelace = d.pop("owedLovelace", UNSET)

        net_lovelace = d.pop("netLovelace", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at, Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)

        _confirmed_at = d.pop("confirmedAt", UNSET)
        confirmed_at: datetime.datetime | Unset
        if isinstance(_confirmed_at, Unset):
            confirmed_at = UNSET
        else:
            confirmed_at = datetime.datetime.fromisoformat(_confirmed_at)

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
