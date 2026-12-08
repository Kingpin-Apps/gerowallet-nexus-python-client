from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reference_script_type import ReferenceScriptType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReferenceScript")


@_attrs_define
class ReferenceScript:
    """CIP-33 reference script carried by the UTxO, encoded identically whichever provider served it. `bytes` is the script
    exactly as the ledger hashes it, so blake2b-224(language tag || bytes) equals `hash`.

        Attributes:
            hash_ (None | str | Unset): Script hash (hex, 28 bytes).
            size (int | None | Unset): Length of `bytes` in bytes: the size the Conway reference-script fee is charged on.
                Null when `bytes` is null. Example: 14.
            type_ (ReferenceScriptType | Unset): Script language.
            bytes_ (None | str | Unset): Script bytes (hex) exactly as the ledger hashes them. Plutus: the serialised
                script, a single CBOR byte string around the flat-encoded program; the same bytes as Koios
                `reference_script.bytes` and Blockfrost `/scripts/{hash}/cbor`. Native: the native-script CBOR. cardano-client-
                lib's `PlutusScript.cborHex` and cardano-cli text envelopes take one more CBOR byte-string layer around a Plutus
                script. Null when the bytes cannot be produced in this form; `hash` is still given. Example:
                4d01000033222220051200120011.
            json (Any | None | Unset): Always null.
    """

    hash_: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    type_: ReferenceScriptType | Unset = UNSET
    bytes_: None | str | Unset = UNSET
    json: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        bytes_: None | str | Unset
        if isinstance(self.bytes_, Unset):
            bytes_ = UNSET
        else:
            bytes_ = self.bytes_

        json: Any | None | Unset
        if isinstance(self.json, Unset):
            json = UNSET
        else:
            json = self.json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if size is not UNSET:
            field_dict["size"] = size
        if type_ is not UNSET:
            field_dict["type"] = type_
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if json is not UNSET:
            field_dict["json"] = json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: ReferenceScriptType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ReferenceScriptType(_type_)

        def _parse_bytes_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bytes_ = _parse_bytes_(d.pop("bytes", UNSET))

        def _parse_json(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        json = _parse_json(d.pop("json", UNSET))

        reference_script = cls(
            hash_=hash_,
            size=size,
            type_=type_,
            bytes_=bytes_,
            json=json,
        )

        reference_script.additional_properties = d
        return reference_script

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
