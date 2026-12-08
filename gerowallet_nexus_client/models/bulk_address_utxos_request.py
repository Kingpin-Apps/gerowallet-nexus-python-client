from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BulkAddressUtxosRequest")


@_attrs_define
class BulkAddressUtxosRequest:
    """Bulk address UTxO lookup request

    Attributes:
        addresses (list[str]): Cardano addresses, max 50 per call Example:
            ['addr1qxy8p07tr8k3x5nc4sr77gvkcs7g54rd0dtwjyeuc4x0dhqxq6xg4d6dxr5x5qa6a3g2p6a0f7yq5j6l9k2z0t7lqvsqk8j0z'].
    """

    addresses: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        addresses = self.addresses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "addresses": addresses,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        addresses = cast(list[str], d.pop("addresses"))

        bulk_address_utxos_request = cls(
            addresses=addresses,
        )

        bulk_address_utxos_request.additional_properties = d
        return bulk_address_utxos_request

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
