from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_amount import MarketDataAmount


T = TypeVar("T", bound="MarketDataUtxo")


@_attrs_define
class MarketDataUtxo:
    """
    Attributes:
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        address (None | str | Unset):
        amount (list[MarketDataAmount] | None | Unset):
        data_hash (None | str | Unset):
        inline_datum (None | str | Unset):
        reference_script_hash (None | str | Unset):
        epoch (int | None | Unset):
        block_number (int | None | Unset):
        block_time (int | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    address: None | str | Unset = UNSET
    amount: list[MarketDataAmount] | None | Unset = UNSET
    data_hash: None | str | Unset = UNSET
    inline_datum: None | str | Unset = UNSET
    reference_script_hash: None | str | Unset = UNSET
    epoch: int | None | Unset = UNSET
    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        amount: list[dict[str, Any]] | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        elif isinstance(self.amount, list):
            amount = []
            for amount_type_0_item_data in self.amount:
                amount_type_0_item = amount_type_0_item_data.to_dict()
                amount.append(amount_type_0_item)

        else:
            amount = self.amount

        data_hash: None | str | Unset
        if isinstance(self.data_hash, Unset):
            data_hash = UNSET
        else:
            data_hash = self.data_hash

        inline_datum: None | str | Unset
        if isinstance(self.inline_datum, Unset):
            inline_datum = UNSET
        else:
            inline_datum = self.inline_datum

        reference_script_hash: None | str | Unset
        if isinstance(self.reference_script_hash, Unset):
            reference_script_hash = UNSET
        else:
            reference_script_hash = self.reference_script_hash

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        block_number: int | None | Unset
        if isinstance(self.block_number, Unset):
            block_number = UNSET
        else:
            block_number = self.block_number

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if address is not UNSET:
            field_dict["address"] = address
        if amount is not UNSET:
            field_dict["amount"] = amount
        if data_hash is not UNSET:
            field_dict["data_hash"] = data_hash
        if inline_datum is not UNSET:
            field_dict["inline_datum"] = inline_datum
        if reference_script_hash is not UNSET:
            field_dict["reference_script_hash"] = reference_script_hash
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if block_number is not UNSET:
            field_dict["block_number"] = block_number
        if block_time is not UNSET:
            field_dict["block_time"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_amount import MarketDataAmount

        d = dict(src_dict)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("tx_hash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("output_index", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_amount(data: object) -> list[MarketDataAmount] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                amount_type_0 = []
                _amount_type_0 = data
                for amount_type_0_item_data in _amount_type_0:
                    amount_type_0_item = MarketDataAmount.from_dict(amount_type_0_item_data)

                    amount_type_0.append(amount_type_0_item)

                return amount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataAmount] | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_data_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_hash = _parse_data_hash(d.pop("data_hash", UNSET))

        def _parse_inline_datum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inline_datum = _parse_inline_datum(d.pop("inline_datum", UNSET))

        def _parse_reference_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_script_hash = _parse_reference_script_hash(d.pop("reference_script_hash", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("block_number", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("block_time", UNSET))

        market_data_utxo = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            address=address,
            amount=amount,
            data_hash=data_hash,
            inline_datum=inline_datum,
            reference_script_hash=reference_script_hash,
            epoch=epoch,
            block_number=block_number,
            block_time=block_time,
        )

        market_data_utxo.additional_properties = d
        return market_data_utxo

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
