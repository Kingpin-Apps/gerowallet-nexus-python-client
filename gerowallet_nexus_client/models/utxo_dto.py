from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.amount_dto import AmountDto
    from ..models.utxo_dto_inline_datum_json import UtxoDtoInlineDatumJson


T = TypeVar("T", bound="UtxoDto")


@_attrs_define
class UtxoDto:
    """
    Attributes:
        collateral (bool | Unset):
        reference (bool | Unset):
        tx_hash (str | Unset):
        output_index (int | Unset):
        owner_addr (str | Unset):
        owner_stake_addr (str | Unset):
        owner_payment_credential (str | Unset):
        owner_stake_credential (str | Unset):
        amounts (list[AmountDto] | Unset):
        lovelace_amount (int | Unset):
        data_hash (str | Unset):
        inline_datum (str | Unset):
        inline_datum_json (UtxoDtoInlineDatumJson | Unset):
        reference_script_hash (str | Unset): Hash of the CIP-33 reference script the UTxO carries (hex, 28 bytes).
        script_ref (str | Unset): The UTxO's CIP-33 reference script as hex CBOR `[language_tag, script]`: the
            transaction output's `script_ref` without its tag-24 wrapper, identical whichever provider served it. Tags: 0
            native, 1 PlutusV1, 2 PlutusV2, 3 PlutusV3. For Plutus the script element is a CBOR byte string holding the
            serialised script, so the flat program sits two byte-string layers deep; blake2b-224(tag || that byte string's
            content) equals `reference_script_hash`. For native the element is the native-script CBOR itself. Null when the
            provider cannot supply the script; `reference_script_hash` is still given. Example:
            82014e4d01000033222220051200120011.
        block_number (int | Unset):
        block_time (int | Unset):
        slot (int | Unset):
        block_hash (str | Unset):
        epoch (int | Unset):
        consumed_by_tx (str | Unset): Hash of the transaction that spent this output, as of the provider's chain tip;
            null while it is unspent.
        spent (bool | Unset): Whether the output has been spent, as of the provider's chain tip. Returned by `POST
            /api/transactions/utxos` only.
        checked_at_slot (int | Unset): Absolute slot of the block `spent` and `consumed_by_tx` were checked against: the
            answer holds as of at least this block. Compare it with your own view of the chain tip and treat a lagging value
            as not yet confirmed. Absent when the answering provider cannot name the block. Returned by `POST
            /api/transactions/utxos` only.
        checked_at_block (int | Unset): Height of the block named by `checked_at_slot`. Returned by `POST
            /api/transactions/utxos` only.
        checked_at_block_hash (str | Unset): Hash of the block named by `checked_at_slot`. Returned by `POST
            /api/transactions/utxos` only.
        is_collateral_return (bool | Unset):
    """

    collateral: bool | Unset = UNSET
    reference: bool | Unset = UNSET
    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    owner_addr: str | Unset = UNSET
    owner_stake_addr: str | Unset = UNSET
    owner_payment_credential: str | Unset = UNSET
    owner_stake_credential: str | Unset = UNSET
    amounts: list[AmountDto] | Unset = UNSET
    lovelace_amount: int | Unset = UNSET
    data_hash: str | Unset = UNSET
    inline_datum: str | Unset = UNSET
    inline_datum_json: UtxoDtoInlineDatumJson | Unset = UNSET
    reference_script_hash: str | Unset = UNSET
    script_ref: str | Unset = UNSET
    block_number: int | Unset = UNSET
    block_time: int | Unset = UNSET
    slot: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    epoch: int | Unset = UNSET
    consumed_by_tx: str | Unset = UNSET
    spent: bool | Unset = UNSET
    checked_at_slot: int | Unset = UNSET
    checked_at_block: int | Unset = UNSET
    checked_at_block_hash: str | Unset = UNSET
    is_collateral_return: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        collateral = self.collateral

        reference = self.reference

        tx_hash = self.tx_hash

        output_index = self.output_index

        owner_addr = self.owner_addr

        owner_stake_addr = self.owner_stake_addr

        owner_payment_credential = self.owner_payment_credential

        owner_stake_credential = self.owner_stake_credential

        amounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.amounts, Unset):
            amounts = []
            for amounts_item_data in self.amounts:
                amounts_item = amounts_item_data.to_dict()
                amounts.append(amounts_item)

        lovelace_amount = self.lovelace_amount

        data_hash = self.data_hash

        inline_datum = self.inline_datum

        inline_datum_json: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inline_datum_json, Unset):
            inline_datum_json = self.inline_datum_json.to_dict()

        reference_script_hash = self.reference_script_hash

        script_ref = self.script_ref

        block_number = self.block_number

        block_time = self.block_time

        slot = self.slot

        block_hash = self.block_hash

        epoch = self.epoch

        consumed_by_tx = self.consumed_by_tx

        spent = self.spent

        checked_at_slot = self.checked_at_slot

        checked_at_block = self.checked_at_block

        checked_at_block_hash = self.checked_at_block_hash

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
        from ..models.utxo_dto_inline_datum_json import UtxoDtoInlineDatumJson

        d = dict(src_dict)
        collateral = d.pop("collateral", UNSET)

        reference = d.pop("reference", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        output_index = d.pop("output_index", UNSET)

        owner_addr = d.pop("owner_addr", UNSET)

        owner_stake_addr = d.pop("owner_stake_addr", UNSET)

        owner_payment_credential = d.pop("owner_payment_credential", UNSET)

        owner_stake_credential = d.pop("owner_stake_credential", UNSET)

        _amounts = d.pop("amounts", UNSET)
        amounts: list[AmountDto] | Unset = UNSET
        if _amounts is not UNSET:
            amounts = []
            for amounts_item_data in _amounts:
                amounts_item = AmountDto.from_dict(amounts_item_data)

                amounts.append(amounts_item)

        lovelace_amount = d.pop("lovelace_amount", UNSET)

        data_hash = d.pop("data_hash", UNSET)

        inline_datum = d.pop("inline_datum", UNSET)

        _inline_datum_json = d.pop("inline_datum_json", UNSET)
        inline_datum_json: UtxoDtoInlineDatumJson | Unset
        if isinstance(_inline_datum_json, Unset):
            inline_datum_json = UNSET
        else:
            inline_datum_json = UtxoDtoInlineDatumJson.from_dict(_inline_datum_json)

        reference_script_hash = d.pop("reference_script_hash", UNSET)

        script_ref = d.pop("script_ref", UNSET)

        block_number = d.pop("block_number", UNSET)

        block_time = d.pop("block_time", UNSET)

        slot = d.pop("slot", UNSET)

        block_hash = d.pop("block_hash", UNSET)

        epoch = d.pop("epoch", UNSET)

        consumed_by_tx = d.pop("consumed_by_tx", UNSET)

        spent = d.pop("spent", UNSET)

        checked_at_slot = d.pop("checked_at_slot", UNSET)

        checked_at_block = d.pop("checked_at_block", UNSET)

        checked_at_block_hash = d.pop("checked_at_block_hash", UNSET)

        is_collateral_return = d.pop("is_collateral_return", UNSET)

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
