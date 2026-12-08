from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountDelegationDto")


@_attrs_define
class AccountDelegationDto:
    """A stake-delegation certificate

    Attributes:
        pool_id (str | Unset): Pool the certificate delegated to, bech32 Example:
            pool1z5uqdk7dzdxaae5633fqfcu2eqzy3a3rgtuvy087fdld7yws0xt.
        tx_hash (str | Unset): Transaction carrying the certificate Example:
            841cca81da918feb9fa7257a34630eac95794be712ed3faae6df64f215ce25f2.
        slot (int | Unset): Absolute slot of that transaction Example: 4493600.
        epoch (int | Unset): Epoch of that transaction Example: 208.
        cert_index (int | Unset): Index of the certificate within its transaction Example: 1.
    """

    pool_id: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    slot: int | Unset = UNSET
    epoch: int | Unset = UNSET
    cert_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        tx_hash = self.tx_hash

        slot = self.slot

        epoch = self.epoch

        cert_index = self.cert_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if slot is not UNSET:
            field_dict["slot"] = slot
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if cert_index is not UNSET:
            field_dict["certIndex"] = cert_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("poolId", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        slot = d.pop("slot", UNSET)

        epoch = d.pop("epoch", UNSET)

        cert_index = d.pop("certIndex", UNSET)

        account_delegation_dto = cls(
            pool_id=pool_id,
            tx_hash=tx_hash,
            slot=slot,
            epoch=epoch,
            cert_index=cert_index,
        )

        account_delegation_dto.additional_properties = d
        return account_delegation_dto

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
