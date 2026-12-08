from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        order_tx_hash (None | str | Unset):
        order_output_index (int | None | Unset):
        owner_address (None | str | Unset):
        change_address (None | str | Unset):
        utxos (list[MarketDataUtxoInput] | None | Unset):
        collateral_utxo (MarketDataUtxoInput | None | Unset):
    """

    order_tx_hash: None | str | Unset = UNSET
    order_output_index: int | None | Unset = UNSET
    owner_address: None | str | Unset = UNSET
    change_address: None | str | Unset = UNSET
    utxos: list[MarketDataUtxoInput] | None | Unset = UNSET
    collateral_utxo: MarketDataUtxoInput | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_utxo_input import MarketDataUtxoInput

        order_tx_hash: None | str | Unset
        if isinstance(self.order_tx_hash, Unset):
            order_tx_hash = UNSET
        else:
            order_tx_hash = self.order_tx_hash

        order_output_index: int | None | Unset
        if isinstance(self.order_output_index, Unset):
            order_output_index = UNSET
        else:
            order_output_index = self.order_output_index

        owner_address: None | str | Unset
        if isinstance(self.owner_address, Unset):
            owner_address = UNSET
        else:
            owner_address = self.owner_address

        change_address: None | str | Unset
        if isinstance(self.change_address, Unset):
            change_address = UNSET
        else:
            change_address = self.change_address

        utxos: list[dict[str, Any]] | None | Unset
        if isinstance(self.utxos, Unset):
            utxos = UNSET
        elif isinstance(self.utxos, list):
            utxos = []
            for utxos_type_0_item_data in self.utxos:
                utxos_type_0_item = utxos_type_0_item_data.to_dict()
                utxos.append(utxos_type_0_item)

        else:
            utxos = self.utxos

        collateral_utxo: dict[str, Any] | None | Unset
        if isinstance(self.collateral_utxo, Unset):
            collateral_utxo = UNSET
        elif isinstance(self.collateral_utxo, MarketDataUtxoInput):
            collateral_utxo = self.collateral_utxo.to_dict()
        else:
            collateral_utxo = self.collateral_utxo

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

        def _parse_order_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_tx_hash = _parse_order_tx_hash(d.pop("orderTxHash", UNSET))

        def _parse_order_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_output_index = _parse_order_output_index(d.pop("orderOutputIndex", UNSET))

        def _parse_owner_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_address = _parse_owner_address(d.pop("ownerAddress", UNSET))

        def _parse_change_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_address = _parse_change_address(d.pop("changeAddress", UNSET))

        def _parse_utxos(data: object) -> list[MarketDataUtxoInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                utxos_type_0 = []
                _utxos_type_0 = data
                for utxos_type_0_item_data in _utxos_type_0:
                    utxos_type_0_item = MarketDataUtxoInput.from_dict(utxos_type_0_item_data)

                    utxos_type_0.append(utxos_type_0_item)

                return utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataUtxoInput] | None | Unset, data)

        utxos = _parse_utxos(d.pop("utxos", UNSET))

        def _parse_collateral_utxo(data: object) -> MarketDataUtxoInput | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                collateral_utxo_type_0 = MarketDataUtxoInput.from_dict(data)

                return collateral_utxo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataUtxoInput | None | Unset, data)

        collateral_utxo = _parse_collateral_utxo(d.pop("collateralUtxo", UNSET))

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
