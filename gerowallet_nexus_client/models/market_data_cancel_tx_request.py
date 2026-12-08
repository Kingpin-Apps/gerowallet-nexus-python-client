from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_utxo_input import MarketDataUtxoInput


T = TypeVar("T", bound="MarketDataCancelTxRequest")


@_attrs_define
class MarketDataCancelTxRequest:
    """
    Attributes:
        order_tx_hash (str | Unset):
        order_output_index (int | Unset):
        owner_address (str | Unset):
        change_address (str | Unset):
        utxos (list[MarketDataUtxoInput] | Unset):
        collateral_utxo (MarketDataUtxoInput | Unset):
    """

    order_tx_hash: str | Unset = UNSET
    order_output_index: int | Unset = UNSET
    owner_address: str | Unset = UNSET
    change_address: str | Unset = UNSET
    utxos: list[MarketDataUtxoInput] | Unset = UNSET
    collateral_utxo: MarketDataUtxoInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order_tx_hash = self.order_tx_hash

        order_output_index = self.order_output_index

        owner_address = self.owner_address

        change_address = self.change_address

        utxos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.utxos, Unset):
            utxos = []
            for utxos_item_data in self.utxos:
                utxos_item = utxos_item_data.to_dict()
                utxos.append(utxos_item)

        collateral_utxo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.collateral_utxo, Unset):
            collateral_utxo = self.collateral_utxo.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if order_tx_hash is not UNSET:
            field_dict["orderTxHash"] = order_tx_hash
        if order_output_index is not UNSET:
            field_dict["orderOutputIndex"] = order_output_index
        if owner_address is not UNSET:
            field_dict["ownerAddress"] = owner_address
        if change_address is not UNSET:
            field_dict["changeAddress"] = change_address
        if utxos is not UNSET:
            field_dict["utxos"] = utxos
        if collateral_utxo is not UNSET:
            field_dict["collateralUtxo"] = collateral_utxo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_utxo_input import MarketDataUtxoInput

        d = dict(src_dict)
        order_tx_hash = d.pop("orderTxHash", UNSET)

        order_output_index = d.pop("orderOutputIndex", UNSET)

        owner_address = d.pop("ownerAddress", UNSET)

        change_address = d.pop("changeAddress", UNSET)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[MarketDataUtxoInput] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = MarketDataUtxoInput.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        _collateral_utxo = d.pop("collateralUtxo", UNSET)
        collateral_utxo: MarketDataUtxoInput | Unset
        if isinstance(_collateral_utxo, Unset):
            collateral_utxo = UNSET
        else:
            collateral_utxo = MarketDataUtxoInput.from_dict(_collateral_utxo)

        market_data_cancel_tx_request = cls(
            order_tx_hash=order_tx_hash,
            order_output_index=order_output_index,
            owner_address=owner_address,
            change_address=change_address,
            utxos=utxos,
            collateral_utxo=collateral_utxo,
        )

        market_data_cancel_tx_request.additional_properties = d
        return market_data_cancel_tx_request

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
