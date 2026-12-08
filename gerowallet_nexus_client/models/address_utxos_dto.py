from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_utxo_dto import AddressUtxoDto


T = TypeVar("T", bound="AddressUtxosDto")


@_attrs_define
class AddressUtxosDto:
    """UTxOs held by one address, as returned by the bulk address lookup

    Attributes:
        address (str | Unset): The address exactly as it appeared in the request Example:
            addr1qxy8p07tr8k3x5nc4sr77gvkcs7g54rd0dtwjyeuc4x0dhqxq6xg4d6dxr5x5qa6a3g2p6a0f7yq5j6l9k2z0t7lqvsqk8j0z.
        utxos (list[AddressUtxoDto] | Unset): Unspent UTxOs at the address, newest first. Empty when the address holds
            none.
        truncated (bool | Unset): Present and true only when the server cut the batch short: it exceeded the row cap, or
            a lower one the server applies under load. The whole response is then incomplete, including entries that look
            empty: split the request into smaller batches. If a batch of one address is still flagged, retry it, or page
            that address with GET /api/addresses/{address}/utxos. Example: True.
    """

    address: str | Unset = UNSET
    utxos: list[AddressUtxoDto] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        utxos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.utxos, Unset):
            utxos = []
            for utxos_item_data in self.utxos:
                utxos_item = utxos_item_data.to_dict()
                utxos.append(utxos_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_utxo_dto import AddressUtxoDto

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[AddressUtxoDto] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = AddressUtxoDto.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        truncated = d.pop("truncated", UNSET)

        address_utxos_dto = cls(
            address=address,
            utxos=utxos,
            truncated=truncated,
        )

        address_utxos_dto.additional_properties = d
        return address_utxos_dto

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
