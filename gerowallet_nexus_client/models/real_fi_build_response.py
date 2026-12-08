from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealFiBuildResponse")


@_attrs_define
class RealFiBuildResponse:
    """An unsigned RealFi order transaction

    Attributes:
        tx_cbor (None | str | Unset): The unsigned transaction, CBOR hex
        tx_hash (None | str | Unset): The transaction id it will have once signed and submitted
        unlock_slot (None | str | Unset): Unstake only: the timelock slot the later claim must be rebuilt from. Store it
            against the order — it cannot be re-derived. Example: 132871930.
    """

    tx_cbor: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    unlock_slot: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_cbor: None | str | Unset
        if isinstance(self.tx_cbor, Unset):
            tx_cbor = UNSET
        else:
            tx_cbor = self.tx_cbor

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        unlock_slot: None | str | Unset
        if isinstance(self.unlock_slot, Unset):
            unlock_slot = UNSET
        else:
            unlock_slot = self.unlock_slot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_cbor is not UNSET:
            field_dict["txCbor"] = tx_cbor
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if unlock_slot is not UNSET:
            field_dict["unlockSlot"] = unlock_slot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_tx_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_cbor = _parse_tx_cbor(d.pop("txCbor", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_unlock_slot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unlock_slot = _parse_unlock_slot(d.pop("unlockSlot", UNSET))

        real_fi_build_response = cls(
            tx_cbor=tx_cbor,
            tx_hash=tx_hash,
            unlock_slot=unlock_slot,
        )

        real_fi_build_response.additional_properties = d
        return real_fi_build_response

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
