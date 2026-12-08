from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitUnshieldedTxRequest")


@_attrs_define
class SubmitUnshieldedTxRequest:
    """
    Attributes:
        signed_tx_hex (str):
        wait_for (None | str | Unset):
    """

    signed_tx_hex: str
    wait_for: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        signed_tx_hex = self.signed_tx_hex

        wait_for: None | str | Unset
        if isinstance(self.wait_for, Unset):
            wait_for = UNSET
        else:
            wait_for = self.wait_for

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "signedTxHex": signed_tx_hex,
            }
        )
        if wait_for is not UNSET:
            field_dict["waitFor"] = wait_for

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        signed_tx_hex = d.pop("signedTxHex")

        def _parse_wait_for(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wait_for = _parse_wait_for(d.pop("waitFor", UNSET))

        submit_unshielded_tx_request = cls(
            signed_tx_hex=signed_tx_hex,
            wait_for=wait_for,
        )

        submit_unshielded_tx_request.additional_properties = d
        return submit_unshielded_tx_request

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
