from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountDelegationDto")


@_attrs_define
class AccountDelegationDto:
    """A stake-delegation certificate

    Attributes:
        pool_id (None | str | Unset): Pool the certificate delegated to, bech32 Example:
            pool1z5uqdk7dzdxaae5633fqfcu2eqzy3a3rgtuvy087fdld7yws0xt.
        tx_hash (None | str | Unset): Transaction carrying the certificate Example:
            841cca81da918feb9fa7257a34630eac95794be712ed3faae6df64f215ce25f2.
        slot (int | None | Unset): Absolute slot of that transaction Example: 4493600.
        epoch (int | None | Unset): Epoch of that transaction Example: 208.
        cert_index (int | None | Unset): Index of the certificate within its transaction Example: 1.
    """

    pool_id: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    slot: int | None | Unset = UNSET
    epoch: int | None | Unset = UNSET
    cert_index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        cert_index: int | None | Unset
        if isinstance(self.cert_index, Unset):
            cert_index = UNSET
        else:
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

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_cert_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cert_index = _parse_cert_index(d.pop("certIndex", UNSET))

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
