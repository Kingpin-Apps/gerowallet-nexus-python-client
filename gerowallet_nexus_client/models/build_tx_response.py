from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildTxResponse")


@_attrs_define
class BuildTxResponse:
    """
    Attributes:
        tx_cbor (str | Unset):
        tx_hash (str | Unset):
        estimated_fee (str | Unset):
        estimated_signatures (int | Unset):
    """

    tx_cbor: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    estimated_fee: str | Unset = UNSET
    estimated_signatures: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_cbor = self.tx_cbor

        tx_hash = self.tx_hash

        estimated_fee = self.estimated_fee

        estimated_signatures = self.estimated_signatures

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_cbor is not UNSET:
            field_dict["tx_cbor"] = tx_cbor
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if estimated_fee is not UNSET:
            field_dict["estimated_fee"] = estimated_fee
        if estimated_signatures is not UNSET:
            field_dict["estimated_signatures"] = estimated_signatures

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_cbor = d.pop("tx_cbor", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        estimated_fee = d.pop("estimated_fee", UNSET)

        estimated_signatures = d.pop("estimated_signatures", UNSET)

        build_tx_response = cls(
            tx_cbor=tx_cbor,
            tx_hash=tx_hash,
            estimated_fee=estimated_fee,
            estimated_signatures=estimated_signatures,
        )

        build_tx_response.additional_properties = d
        return build_tx_response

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
