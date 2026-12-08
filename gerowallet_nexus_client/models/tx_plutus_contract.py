from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plutus_script_input import PlutusScriptInput


T = TypeVar("T", bound="TxPlutusContract")


@_attrs_define
class TxPlutusContract:
    """
    Attributes:
        address (None | str | Unset):
        script_hash (None | str | Unset):
        bytecode (None | str | Unset):
        size (int | None | Unset):
        valid_contract (bool | None | Unset):
        input_ (None | PlutusScriptInput | Unset):
    """

    address: None | str | Unset = UNSET
    script_hash: None | str | Unset = UNSET
    bytecode: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    valid_contract: bool | None | Unset = UNSET
    input_: None | PlutusScriptInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.plutus_script_input import PlutusScriptInput

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        script_hash: None | str | Unset
        if isinstance(self.script_hash, Unset):
            script_hash = UNSET
        else:
            script_hash = self.script_hash

        bytecode: None | str | Unset
        if isinstance(self.bytecode, Unset):
            bytecode = UNSET
        else:
            bytecode = self.bytecode

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        valid_contract: bool | None | Unset
        if isinstance(self.valid_contract, Unset):
            valid_contract = UNSET
        else:
            valid_contract = self.valid_contract

        input_: dict[str, Any] | None | Unset
        if isinstance(self.input_, Unset):
            input_ = UNSET
        elif isinstance(self.input_, PlutusScriptInput):
            input_ = self.input_.to_dict()
        else:
            input_ = self.input_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if script_hash is not UNSET:
            field_dict["script_hash"] = script_hash
        if bytecode is not UNSET:
            field_dict["bytecode"] = bytecode
        if size is not UNSET:
            field_dict["size"] = size
        if valid_contract is not UNSET:
            field_dict["valid_contract"] = valid_contract
        if input_ is not UNSET:
            field_dict["input"] = input_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plutus_script_input import PlutusScriptInput

        d = dict(src_dict)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_hash = _parse_script_hash(d.pop("script_hash", UNSET))

        def _parse_bytecode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bytecode = _parse_bytecode(d.pop("bytecode", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_valid_contract(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        valid_contract = _parse_valid_contract(d.pop("valid_contract", UNSET))

        def _parse_input_(data: object) -> None | PlutusScriptInput | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_type_0 = PlutusScriptInput.from_dict(data)

                return input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlutusScriptInput | Unset, data)

        input_ = _parse_input_(d.pop("input", UNSET))

        tx_plutus_contract = cls(
            address=address,
            script_hash=script_hash,
            bytecode=bytecode,
            size=size,
            valid_contract=valid_contract,
            input_=input_,
        )

        tx_plutus_contract.additional_properties = d
        return tx_plutus_contract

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
