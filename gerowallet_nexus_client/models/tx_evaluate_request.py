from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TxEvaluateRequest")


@_attrs_define
class TxEvaluateRequest:
    """
    Attributes:
        cbor (str): Transaction CBOR (hex)
        additional_utxo_set (Any | None | Unset): Additional UTxO set in Ogmios format (optional)
    """

    cbor: str
    additional_utxo_set: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cbor = self.cbor

        additional_utxo_set: Any | None | Unset
        if isinstance(self.additional_utxo_set, Unset):
            additional_utxo_set = UNSET
        else:
            additional_utxo_set = self.additional_utxo_set

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cbor": cbor,
            }
        )
        if additional_utxo_set is not UNSET:
            field_dict["additionalUtxoSet"] = additional_utxo_set

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cbor = d.pop("cbor")

        def _parse_additional_utxo_set(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        additional_utxo_set = _parse_additional_utxo_set(d.pop("additionalUtxoSet", UNSET))

        tx_evaluate_request = cls(
            cbor=cbor,
            additional_utxo_set=additional_utxo_set,
        )

        tx_evaluate_request.additional_properties = d
        return tx_evaluate_request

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
