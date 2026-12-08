from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        address (str | Unset):
        script_hash (str | Unset):
        bytecode (str | Unset):
        size (int | Unset):
        valid_contract (bool | Unset):
        input_ (PlutusScriptInput | Unset):
    """

    address: str | Unset = UNSET
    script_hash: str | Unset = UNSET
    bytecode: str | Unset = UNSET
    size: int | Unset = UNSET
    valid_contract: bool | Unset = UNSET
    input_: PlutusScriptInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        script_hash = self.script_hash

        bytecode = self.bytecode

        size = self.size

        valid_contract = self.valid_contract

        input_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = self.input_.to_dict()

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
        address = d.pop("address", UNSET)

        script_hash = d.pop("script_hash", UNSET)

        bytecode = d.pop("bytecode", UNSET)

        size = d.pop("size", UNSET)

        valid_contract = d.pop("valid_contract", UNSET)

        _input_ = d.pop("input", UNSET)
        input_: PlutusScriptInput | Unset
        if isinstance(_input_, Unset):
            input_ = UNSET
        else:
            input_ = PlutusScriptInput.from_dict(_input_)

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
