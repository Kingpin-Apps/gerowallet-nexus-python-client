from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.amount_dto import AmountDto
    from ..models.utxo_dto_inline_datum_json_type_0 import UtxoDtoInlineDatumJsonType0


T = TypeVar("T", bound="UtxoDto")


@_attrs_define
class UtxoDto:
    """
    Attributes:
        collateral (bool | None | Unset):
        reference (bool | None | Unset):
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        owner_addr (None | str | Unset):
        owner_stake_addr (None | str | Unset):
        owner_payment_credential (None | str | Unset):
        owner_stake_credential (None | str | Unset):
        amounts (list[AmountDto] | None | Unset):
        lovelace_amount (int | None | Unset):
        data_hash (None | str | Unset):
        inline_datum (None | str | Unset):
        inline_datum_json (None | Unset | UtxoDtoInlineDatumJsonType0):
        reference_script_hash (None | str | Unset): Hash of the CIP-33 reference script the UTxO carries (hex, 28
            bytes).
        script_ref (None | str | Unset): The UTxO's CIP-33 reference script as hex CBOR `[language_tag, script]`: the
            transaction output's `script_ref` without its tag-24 wrapper, identical whichever provider served it. Tags: 0
            native, 1 PlutusV1, 2 PlutusV2, 3 PlutusV3. For Plutus the script element is a CBOR byte string holding the
            serialised script, so the flat program sits two byte-string layers deep; blake2b-224(tag || that byte string's
            content) equals `reference_script_hash`. For native the element is the native-script CBOR itself. Null when the
            provider cannot supply the script; `reference_script_hash` is still given. Example:
            82014e4d01000033222220051200120011.
        block_number (int | None | Unset):
        block_time (int | None | Unset):
        slot (int | None | Unset):
        block_hash (None | str | Unset):
        epoch (int | None | Unset):
        consumed_by_tx (None | str | Unset): Hash of the transaction that spent this output, as of the provider's chain
            tip; null while it is unspent.
        spent (bool | None | Unset): Whether the output has been spent, as of the provider's chain tip. Returned by
            `POST /api/transactions/utxos` only.
        checked_at_slot (int | None | Unset): Absolute slot of the block `spent` and `consumed_by_tx` were checked
            against: the answer holds as of at least this block. Compare it with your own view of the chain tip and treat a
            lagging value as not yet confirmed. Absent when the answering provider cannot name the block. Returned by `POST
            /api/transactions/utxos` only.
        checked_at_block (int | None | Unset): Height of the block named by `checked_at_slot`. Returned by `POST
            /api/transactions/utxos` only.
        checked_at_block_hash (None | str | Unset): Hash of the block named by `checked_at_slot`. Returned by `POST
            /api/transactions/utxos` only.
        is_collateral_return (bool | None | Unset):
    """

    collateral: bool | None | Unset = UNSET
    reference: bool | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    owner_addr: None | str | Unset = UNSET
    owner_stake_addr: None | str | Unset = UNSET
    owner_payment_credential: None | str | Unset = UNSET
    owner_stake_credential: None | str | Unset = UNSET
    amounts: list[AmountDto] | None | Unset = UNSET
    lovelace_amount: int | None | Unset = UNSET
    data_hash: None | str | Unset = UNSET
    inline_datum: None | str | Unset = UNSET
    inline_datum_json: None | Unset | UtxoDtoInlineDatumJsonType0 = UNSET
    reference_script_hash: None | str | Unset = UNSET
    script_ref: None | str | Unset = UNSET
    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    epoch: int | None | Unset = UNSET
    consumed_by_tx: None | str | Unset = UNSET
    spent: bool | None | Unset = UNSET
    checked_at_slot: int | None | Unset = UNSET
    checked_at_block: int | None | Unset = UNSET
    checked_at_block_hash: None | str | Unset = UNSET
    is_collateral_return: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.utxo_dto_inline_datum_json_type_0 import UtxoDtoInlineDatumJsonType0

        collateral: bool | None | Unset
        if isinstance(self.collateral, Unset):
            collateral = UNSET
        else:
            collateral = self.collateral

        reference: bool | None | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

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

        lovelace_amount: int | None | Unset
        if isinstance(self.lovelace_amount, Unset):
            lovelace_amount = UNSET
        else:
            lovelace_amount = self.lovelace_amount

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

        inline_datum_json: dict[str, Any] | None | Unset
        if isinstance(self.inline_datum_json, Unset):
            inline_datum_json = UNSET
        elif isinstance(self.inline_datum_json, UtxoDtoInlineDatumJsonType0):
            inline_datum_json = self.inline_datum_json.to_dict()
        else:
            inline_datum_json = self.inline_datum_json

        reference_script_hash: None | str | Unset
        if isinstance(self.reference_script_hash, Unset):
            reference_script_hash = UNSET
        else:
            reference_script_hash = self.reference_script_hash

        script_ref: None | str | Unset
        if isinstance(self.script_ref, Unset):
            script_ref = UNSET
        else:
            script_ref = self.script_ref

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

        consumed_by_tx: None | str | Unset
        if isinstance(self.consumed_by_tx, Unset):
            consumed_by_tx = UNSET
        else:
            consumed_by_tx = self.consumed_by_tx

        spent: bool | None | Unset
        if isinstance(self.spent, Unset):
            spent = UNSET
        else:
            spent = self.spent

        checked_at_slot: int | None | Unset
        if isinstance(self.checked_at_slot, Unset):
            checked_at_slot = UNSET
        else:
            checked_at_slot = self.checked_at_slot

        checked_at_block: int | None | Unset
        if isinstance(self.checked_at_block, Unset):
            checked_at_block = UNSET
        else:
            checked_at_block = self.checked_at_block

        checked_at_block_hash: None | str | Unset
        if isinstance(self.checked_at_block_hash, Unset):
            checked_at_block_hash = UNSET
        else:
            checked_at_block_hash = self.checked_at_block_hash

        is_collateral_return: bool | None | Unset
        if isinstance(self.is_collateral_return, Unset):
            is_collateral_return = UNSET
        else:
            is_collateral_return = self.is_collateral_return

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if collateral is not UNSET:
            field_dict["collateral"] = collateral
        if reference is not UNSET:
            field_dict["reference"] = reference
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if owner_addr is not UNSET:
            field_dict["owner_addr"] = owner_addr
        if owner_stake_addr is not UNSET:
            field_dict["owner_stake_addr"] = owner_stake_addr
        if owner_payment_credential is not UNSET:
            field_dict["owner_payment_credential"] = owner_payment_credential
        if owner_stake_credential is not UNSET:
            field_dict["owner_stake_credential"] = owner_stake_credential
        if amounts is not UNSET:
            field_dict["amounts"] = amounts
        if lovelace_amount is not UNSET:
            field_dict["lovelace_amount"] = lovelace_amount
        if data_hash is not UNSET:
            field_dict["data_hash"] = data_hash
        if inline_datum is not UNSET:
            field_dict["inline_datum"] = inline_datum
        if inline_datum_json is not UNSET:
            field_dict["inline_datum_json"] = inline_datum_json
        if reference_script_hash is not UNSET:
            field_dict["reference_script_hash"] = reference_script_hash
        if script_ref is not UNSET:
            field_dict["script_ref"] = script_ref
        if block_number is not UNSET:
            field_dict["block_number"] = block_number
        if block_time is not UNSET:
            field_dict["block_time"] = block_time
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if consumed_by_tx is not UNSET:
            field_dict["consumed_by_tx"] = consumed_by_tx
        if spent is not UNSET:
            field_dict["spent"] = spent
        if checked_at_slot is not UNSET:
            field_dict["checked_at_slot"] = checked_at_slot
        if checked_at_block is not UNSET:
            field_dict["checked_at_block"] = checked_at_block
        if checked_at_block_hash is not UNSET:
            field_dict["checked_at_block_hash"] = checked_at_block_hash
        if is_collateral_return is not UNSET:
            field_dict["is_collateral_return"] = is_collateral_return

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.amount_dto import AmountDto
        from ..models.utxo_dto_inline_datum_json_type_0 import UtxoDtoInlineDatumJsonType0

        d = dict(src_dict)

        def _parse_collateral(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        collateral = _parse_collateral(d.pop("collateral", UNSET))

        def _parse_reference(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))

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

        def _parse_amounts(data: object) -> list[AmountDto] | None | Unset:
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
                    amounts_type_0_item = AmountDto.from_dict(amounts_type_0_item_data)

                    amounts_type_0.append(amounts_type_0_item)

                return amounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AmountDto] | None | Unset, data)

        amounts = _parse_amounts(d.pop("amounts", UNSET))

        def _parse_lovelace_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lovelace_amount = _parse_lovelace_amount(d.pop("lovelace_amount", UNSET))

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

        def _parse_inline_datum_json(data: object) -> None | Unset | UtxoDtoInlineDatumJsonType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inline_datum_json_type_0 = UtxoDtoInlineDatumJsonType0.from_dict(data)

                return inline_datum_json_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UtxoDtoInlineDatumJsonType0, data)

        inline_datum_json = _parse_inline_datum_json(d.pop("inline_datum_json", UNSET))

        def _parse_reference_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_script_hash = _parse_reference_script_hash(d.pop("reference_script_hash", UNSET))

        def _parse_script_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_ref = _parse_script_ref(d.pop("script_ref", UNSET))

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

        def _parse_consumed_by_tx(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consumed_by_tx = _parse_consumed_by_tx(d.pop("consumed_by_tx", UNSET))

        def _parse_spent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        spent = _parse_spent(d.pop("spent", UNSET))

        def _parse_checked_at_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        checked_at_slot = _parse_checked_at_slot(d.pop("checked_at_slot", UNSET))

        def _parse_checked_at_block(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        checked_at_block = _parse_checked_at_block(d.pop("checked_at_block", UNSET))

        def _parse_checked_at_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        checked_at_block_hash = _parse_checked_at_block_hash(d.pop("checked_at_block_hash", UNSET))

        def _parse_is_collateral_return(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_collateral_return = _parse_is_collateral_return(d.pop("is_collateral_return", UNSET))

        utxo_dto = cls(
            collateral=collateral,
            reference=reference,
            tx_hash=tx_hash,
            output_index=output_index,
            owner_addr=owner_addr,
            owner_stake_addr=owner_stake_addr,
            owner_payment_credential=owner_payment_credential,
            owner_stake_credential=owner_stake_credential,
            amounts=amounts,
            lovelace_amount=lovelace_amount,
            data_hash=data_hash,
            inline_datum=inline_datum,
            inline_datum_json=inline_datum_json,
            reference_script_hash=reference_script_hash,
            script_ref=script_ref,
            block_number=block_number,
            block_time=block_time,
            slot=slot,
            block_hash=block_hash,
            epoch=epoch,
            consumed_by_tx=consumed_by_tx,
            spent=spent,
            checked_at_slot=checked_at_slot,
            checked_at_block=checked_at_block,
            checked_at_block_hash=checked_at_block_hash,
            is_collateral_return=is_collateral_return,
        )

        utxo_dto.additional_properties = d
        return utxo_dto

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
