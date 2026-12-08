from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_utxo_dto import AddressUtxoDto


T = TypeVar("T", bound="CredentialUtxosDto")


@_attrs_define
class CredentialUtxosDto:
    """UTxOs held under one payment credential

    Attributes:
        credential (str | Unset): The payment credential exactly as it appeared in the request Example:
            87be75696aea59b41b36415d0b7c8b7a0c21fe3dd5a63939acfbc3a0.
        utxos (list[AddressUtxoDto] | Unset): Unspent UTxOs under the credential, newest first. Empty when it holds
            none.
        truncated (bool | Unset): Present and true only when the batch exceeded the server's row cap. The whole response
            is then incomplete, including entries that look empty: split the request into smaller batches. Example: True.
    """

    credential: str | Unset = UNSET
    utxos: list[AddressUtxoDto] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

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
        if credential is not UNSET:
            field_dict["credential"] = credential
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_utxo_dto import AddressUtxoDto

        d = dict(src_dict)
        credential = d.pop("credential", UNSET)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[AddressUtxoDto] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = AddressUtxoDto.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        truncated = d.pop("truncated", UNSET)

        credential_utxos_dto = cls(
            credential=credential,
            utxos=utxos,
            truncated=truncated,
        )

        credential_utxos_dto.additional_properties = d
        return credential_utxos_dto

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
