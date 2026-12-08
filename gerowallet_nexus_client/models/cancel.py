from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.utxo_ref import UtxoRef


T = TypeVar("T", bound="Cancel")


@_attrs_define
class Cancel:
    """Cancel orders and return their funds

    Attributes:
        change_address (str): The owning wallet's bech32 address
        order_inputs (list[UtxoRef]): The order UTxOs to cancel, from GET /api/realfi/orders
        utxos (list[str] | None | Unset): Optional. The wallet's spendable UTxOs as CIP-30 TransactionUnspentOutput CBOR
            hex, across all its addresses: 1-500, 900,000 hex characters in total at most. Omit to use the UTxOs at
            changeAddress only.
    """

    change_address: str
    order_inputs: list[UtxoRef]
    utxos: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        change_address = self.change_address

        order_inputs = []
        for order_inputs_item_data in self.order_inputs:
            order_inputs_item = order_inputs_item_data.to_dict()
            order_inputs.append(order_inputs_item)

        utxos: list[str] | None | Unset
        if isinstance(self.utxos, Unset):
            utxos = UNSET
        elif isinstance(self.utxos, list):
            utxos = self.utxos

        else:
            utxos = self.utxos

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changeAddress": change_address,
                "orderInputs": order_inputs,
            }
        )
        if utxos is not UNSET:
            field_dict["utxos"] = utxos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.utxo_ref import UtxoRef

        d = dict(src_dict)
        change_address = d.pop("changeAddress")

        order_inputs = []
        _order_inputs = d.pop("orderInputs")
        for order_inputs_item_data in _order_inputs:
            order_inputs_item = UtxoRef.from_dict(order_inputs_item_data)

            order_inputs.append(order_inputs_item)

        def _parse_utxos(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                utxos_type_0 = cast(list[str], data)

                return utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        utxos = _parse_utxos(d.pop("utxos", UNSET))

        cancel = cls(
            change_address=change_address,
            order_inputs=order_inputs,
            utxos=utxos,
        )

        cancel.additional_properties = d
        return cancel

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
