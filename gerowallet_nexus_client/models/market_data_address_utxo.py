from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_amt import MarketDataAmt


T = TypeVar("T", bound="MarketDataAddressUtxo")


@_attrs_define
class MarketDataAddressUtxo:
    """
    Attributes:
        block_number (int | None | Unset):
        block_time (int | None | Unset):
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        slot (int | None | Unset):
        block_hash (None | str | Unset):
        epoch (int | None | Unset):
        owner_addr (None | str | Unset):
        owner_stake_addr (None | str | Unset):
        owner_payment_credential (None | str | Unset):
        owner_stake_credential (None | str | Unset):
        lovelace_amount (int | None | Unset):
        amounts (list[MarketDataAmt] | None | Unset):
        data_hash (None | str | Unset):
        inline_datum (None | str | Unset):
        script_ref (None | str | Unset):
        reference_script_hash (None | str | Unset):
        is_collateral_return (bool | None | Unset):
    """

    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    epoch: int | None | Unset = UNSET
    owner_addr: None | str | Unset = UNSET
    owner_stake_addr: None | str | Unset = UNSET
    owner_payment_credential: None | str | Unset = UNSET
    owner_stake_credential: None | str | Unset = UNSET
    lovelace_amount: int | None | Unset = UNSET
    amounts: list[MarketDataAmt] | None | Unset = UNSET
    data_hash: None | str | Unset = UNSET
    inline_datum: None | str | Unset = UNSET
    script_ref: None | str | Unset = UNSET
    reference_script_hash: None | str | Unset = UNSET
    is_collateral_return: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        owner_addr: None | str | Unset
        if isinstance(self.owner_addr, Unset):
            owner_addr = UNSET
        else:
            owner_addr = self.owner_addr

        owner_stake_addr: None | str | Unset
        if isinstance(self.owner_stake_addr, Unset):
            owner_stake_addr = UNSET
        else:
            owner_stake_addr = self.owner_stake_addr

        owner_payment_credential: None | str | Unset
        if isinstance(self.owner_payment_credential, Unset):
            owner_payment_credential = UNSET
        else:
            owner_payment_credential = self.owner_payment_credential

        owner_stake_credential: None | str | Unset
        if isinstance(self.owner_stake_credential, Unset):
            owner_stake_credential = UNSET
        else:
            owner_stake_credential = self.owner_stake_credential

        lovelace_amount: int | None | Unset
        if isinstance(self.lovelace_amount, Unset):
            lovelace_amount = UNSET
        else:
            lovelace_amount = self.lovelace_amount

        amounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.amounts, Unset):
            amounts = UNSET
        elif isinstance(self.amounts, list):
            amounts = []
            for amounts_type_0_item_data in self.amounts:
                amounts_type_0_item = amounts_type_0_item_data.to_dict()
                amounts.append(amounts_type_0_item)

        else:
            amounts = self.amounts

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

        script_ref: None | str | Unset
        if isinstance(self.script_ref, Unset):
            script_ref = UNSET
        else:
            script_ref = self.script_ref

        reference_script_hash: None | str | Unset
        if isinstance(self.reference_script_hash, Unset):
            reference_script_hash = UNSET
        else:
            reference_script_hash = self.reference_script_hash

        is_collateral_return: bool | None | Unset
        if isinstance(self.is_collateral_return, Unset):
            is_collateral_return = UNSET
        else:
            is_collateral_return = self.is_collateral_return

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_number is not UNSET:
            field_dict["block_number"] = block_number
        if block_time is not UNSET:
            field_dict["block_time"] = block_time
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if owner_addr is not UNSET:
            field_dict["owner_addr"] = owner_addr
        if owner_stake_addr is not UNSET:
            field_dict["owner_stake_addr"] = owner_stake_addr
        if owner_payment_credential is not UNSET:
            field_dict["owner_payment_credential"] = owner_payment_credential
        if owner_stake_credential is not UNSET:
            field_dict["owner_stake_credential"] = owner_stake_credential
        if lovelace_amount is not UNSET:
            field_dict["lovelace_amount"] = lovelace_amount
        if amounts is not UNSET:
            field_dict["amounts"] = amounts
        if data_hash is not UNSET:
            field_dict["data_hash"] = data_hash
        if inline_datum is not UNSET:
            field_dict["inline_datum"] = inline_datum
        if script_ref is not UNSET:
            field_dict["script_ref"] = script_ref
        if reference_script_hash is not UNSET:
            field_dict["reference_script_hash"] = reference_script_hash
        if is_collateral_return is not UNSET:
            field_dict["is_collateral_return"] = is_collateral_return

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_amt import MarketDataAmt

        d = dict(src_dict)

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

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("block_hash", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_owner_addr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_addr = _parse_owner_addr(d.pop("owner_addr", UNSET))

        def _parse_owner_stake_addr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_stake_addr = _parse_owner_stake_addr(d.pop("owner_stake_addr", UNSET))

        def _parse_owner_payment_credential(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_payment_credential = _parse_owner_payment_credential(d.pop("owner_payment_credential", UNSET))

        def _parse_owner_stake_credential(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_stake_credential = _parse_owner_stake_credential(d.pop("owner_stake_credential", UNSET))

        def _parse_lovelace_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lovelace_amount = _parse_lovelace_amount(d.pop("lovelace_amount", UNSET))

        def _parse_amounts(data: object) -> list[MarketDataAmt] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                amounts_type_0 = []
                _amounts_type_0 = data
                for amounts_type_0_item_data in _amounts_type_0:
                    amounts_type_0_item = MarketDataAmt.from_dict(amounts_type_0_item_data)

                    amounts_type_0.append(amounts_type_0_item)

                return amounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataAmt] | None | Unset, data)

        amounts = _parse_amounts(d.pop("amounts", UNSET))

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

        def _parse_script_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_ref = _parse_script_ref(d.pop("script_ref", UNSET))

        def _parse_reference_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_script_hash = _parse_reference_script_hash(d.pop("reference_script_hash", UNSET))

        def _parse_is_collateral_return(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_collateral_return = _parse_is_collateral_return(d.pop("is_collateral_return", UNSET))

        market_data_address_utxo = cls(
            block_number=block_number,
            block_time=block_time,
            tx_hash=tx_hash,
            output_index=output_index,
            slot=slot,
            block_hash=block_hash,
            epoch=epoch,
            owner_addr=owner_addr,
            owner_stake_addr=owner_stake_addr,
            owner_payment_credential=owner_payment_credential,
            owner_stake_credential=owner_stake_credential,
            lovelace_amount=lovelace_amount,
            amounts=amounts,
            data_hash=data_hash,
            inline_datum=inline_datum,
            script_ref=script_ref,
            reference_script_hash=reference_script_hash,
            is_collateral_return=is_collateral_return,
        )

        market_data_address_utxo.additional_properties = d
        return market_data_address_utxo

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
