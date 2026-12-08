from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_balance_dto import AssetBalanceDto
    from ..models.inline_datum_dto import InlineDatumDto
    from ..models.reference_script_dto import ReferenceScriptDto


T = TypeVar("T", bound="AddressUtxoDto")


@_attrs_define
class AddressUtxoDto:
    """
    Attributes:
        tx_hash (str | Unset):
        tx_index (int | Unset):
        address (str | Unset):
        stake_address (str | Unset):
        payment_cred (str | Unset):
        epoch (int | Unset):
        block_height (int | Unset):
        block_time (int | Unset):
        slot (int | Unset):
        value (str | Unset):
        datum_hash (str | Unset):
        inline_datum (InlineDatumDto | Unset):
        reference_script (ReferenceScriptDto | Unset): CIP-33 reference script carried by the UTxO, encoded identically
            whichever provider served it. `bytes` is the script exactly as the ledger hashes it, so blake2b-224(language tag
            || bytes) equals `hash`.
        assets (list[AssetBalanceDto] | Unset):
        spent (bool | Unset):
        block_hash (str | Unset):
        cbor_hex (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    tx_index: int | Unset = UNSET
    address: str | Unset = UNSET
    stake_address: str | Unset = UNSET
    payment_cred: str | Unset = UNSET
    epoch: int | Unset = UNSET
    block_height: int | Unset = UNSET
    block_time: int | Unset = UNSET
    slot: int | Unset = UNSET
    value: str | Unset = UNSET
    datum_hash: str | Unset = UNSET
    inline_datum: InlineDatumDto | Unset = UNSET
    reference_script: ReferenceScriptDto | Unset = UNSET
    assets: list[AssetBalanceDto] | Unset = UNSET
    spent: bool | Unset = UNSET
    block_hash: str | Unset = UNSET
    cbor_hex: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        tx_index = self.tx_index

        address = self.address

        stake_address = self.stake_address

        payment_cred = self.payment_cred

        epoch = self.epoch

        block_height = self.block_height

        block_time = self.block_time

        slot = self.slot

        value = self.value

        datum_hash = self.datum_hash

        inline_datum: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inline_datum, Unset):
            inline_datum = self.inline_datum.to_dict()

        reference_script: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reference_script, Unset):
            reference_script = self.reference_script.to_dict()

        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

        spent = self.spent

        block_hash = self.block_hash

        cbor_hex = self.cbor_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if tx_index is not UNSET:
            field_dict["txIndex"] = tx_index
        if address is not UNSET:
            field_dict["address"] = address
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if payment_cred is not UNSET:
            field_dict["paymentCred"] = payment_cred
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if slot is not UNSET:
            field_dict["slot"] = slot
        if value is not UNSET:
            field_dict["value"] = value
        if datum_hash is not UNSET:
            field_dict["datumHash"] = datum_hash
        if inline_datum is not UNSET:
            field_dict["inlineDatum"] = inline_datum
        if reference_script is not UNSET:
            field_dict["referenceScript"] = reference_script
        if assets is not UNSET:
            field_dict["assets"] = assets
        if spent is not UNSET:
            field_dict["spent"] = spent
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if cbor_hex is not UNSET:
            field_dict["cborHex"] = cbor_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_balance_dto import AssetBalanceDto
        from ..models.inline_datum_dto import InlineDatumDto
        from ..models.reference_script_dto import ReferenceScriptDto

        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        tx_index = d.pop("txIndex", UNSET)

        address = d.pop("address", UNSET)

        stake_address = d.pop("stakeAddress", UNSET)

        payment_cred = d.pop("paymentCred", UNSET)

        epoch = d.pop("epoch", UNSET)

        block_height = d.pop("blockHeight", UNSET)

        block_time = d.pop("blockTime", UNSET)

        slot = d.pop("slot", UNSET)

        value = d.pop("value", UNSET)

        datum_hash = d.pop("datumHash", UNSET)

        _inline_datum = d.pop("inlineDatum", UNSET)
        inline_datum: InlineDatumDto | Unset
        if isinstance(_inline_datum, Unset):
            inline_datum = UNSET
        else:
            inline_datum = InlineDatumDto.from_dict(_inline_datum)

        _reference_script = d.pop("referenceScript", UNSET)
        reference_script: ReferenceScriptDto | Unset
        if isinstance(_reference_script, Unset):
            reference_script = UNSET
        else:
            reference_script = ReferenceScriptDto.from_dict(_reference_script)

        _assets = d.pop("assets", UNSET)
        assets: list[AssetBalanceDto] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = AssetBalanceDto.from_dict(assets_item_data)

                assets.append(assets_item)

        spent = d.pop("spent", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        cbor_hex = d.pop("cborHex", UNSET)

        address_utxo_dto = cls(
            tx_hash=tx_hash,
            tx_index=tx_index,
            address=address,
            stake_address=stake_address,
            payment_cred=payment_cred,
            epoch=epoch,
            block_height=block_height,
            block_time=block_time,
            slot=slot,
            value=value,
            datum_hash=datum_hash,
            inline_datum=inline_datum,
            reference_script=reference_script,
            assets=assets,
            spent=spent,
            block_hash=block_hash,
            cbor_hex=cbor_hex,
        )

        address_utxo_dto.additional_properties = d
        return address_utxo_dto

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
