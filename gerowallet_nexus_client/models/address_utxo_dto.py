from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        tx_hash (None | str | Unset):
        tx_index (int | None | Unset):
        address (None | str | Unset):
        stake_address (None | str | Unset):
        payment_cred (None | str | Unset):
        epoch (int | None | Unset):
        block_height (int | None | Unset):
        block_time (int | None | Unset):
        slot (int | None | Unset):
        value (None | str | Unset):
        datum_hash (None | str | Unset):
        inline_datum (InlineDatumDto | None | Unset):
        reference_script (None | ReferenceScriptDto | Unset):
        assets (list[AssetBalanceDto] | None | Unset):
        spent (bool | None | Unset):
        block_hash (None | str | Unset):
        cbor_hex (None | str | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    tx_index: int | None | Unset = UNSET
    address: None | str | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    payment_cred: None | str | Unset = UNSET
    epoch: int | None | Unset = UNSET
    block_height: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    value: None | str | Unset = UNSET
    datum_hash: None | str | Unset = UNSET
    inline_datum: InlineDatumDto | None | Unset = UNSET
    reference_script: None | ReferenceScriptDto | Unset = UNSET
    assets: list[AssetBalanceDto] | None | Unset = UNSET
    spent: bool | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    cbor_hex: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.inline_datum_dto import InlineDatumDto
        from ..models.reference_script_dto import ReferenceScriptDto

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        tx_index: int | None | Unset
        if isinstance(self.tx_index, Unset):
            tx_index = UNSET
        else:
            tx_index = self.tx_index

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        payment_cred: None | str | Unset
        if isinstance(self.payment_cred, Unset):
            payment_cred = UNSET
        else:
            payment_cred = self.payment_cred

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        block_height: int | None | Unset
        if isinstance(self.block_height, Unset):
            block_height = UNSET
        else:
            block_height = self.block_height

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

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        datum_hash: None | str | Unset
        if isinstance(self.datum_hash, Unset):
            datum_hash = UNSET
        else:
            datum_hash = self.datum_hash

        inline_datum: dict[str, Any] | None | Unset
        if isinstance(self.inline_datum, Unset):
            inline_datum = UNSET
        elif isinstance(self.inline_datum, InlineDatumDto):
            inline_datum = self.inline_datum.to_dict()
        else:
            inline_datum = self.inline_datum

        reference_script: dict[str, Any] | None | Unset
        if isinstance(self.reference_script, Unset):
            reference_script = UNSET
        elif isinstance(self.reference_script, ReferenceScriptDto):
            reference_script = self.reference_script.to_dict()
        else:
            reference_script = self.reference_script

        assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets, Unset):
            assets = UNSET
        elif isinstance(self.assets, list):
            assets = []
            for assets_type_0_item_data in self.assets:
                assets_type_0_item = assets_type_0_item_data.to_dict()
                assets.append(assets_type_0_item)

        else:
            assets = self.assets

        spent: bool | None | Unset
        if isinstance(self.spent, Unset):
            spent = UNSET
        else:
            spent = self.spent

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        cbor_hex: None | str | Unset
        if isinstance(self.cbor_hex, Unset):
            cbor_hex = UNSET
        else:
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

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_tx_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_index = _parse_tx_index(d.pop("txIndex", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_payment_cred(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_cred = _parse_payment_cred(d.pop("paymentCred", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_block_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_height = _parse_block_height(d.pop("blockHeight", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_datum_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datum_hash = _parse_datum_hash(d.pop("datumHash", UNSET))

        def _parse_inline_datum(data: object) -> InlineDatumDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inline_datum_type_0 = InlineDatumDto.from_dict(data)

                return inline_datum_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InlineDatumDto | None | Unset, data)

        inline_datum = _parse_inline_datum(d.pop("inlineDatum", UNSET))

        def _parse_reference_script(data: object) -> None | ReferenceScriptDto | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reference_script_type_0 = ReferenceScriptDto.from_dict(data)

                return reference_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReferenceScriptDto | Unset, data)

        reference_script = _parse_reference_script(d.pop("referenceScript", UNSET))

        def _parse_assets(data: object) -> list[AssetBalanceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_type_0 = []
                _assets_type_0 = data
                for assets_type_0_item_data in _assets_type_0:
                    assets_type_0_item = AssetBalanceDto.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AssetBalanceDto] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        def _parse_spent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        spent = _parse_spent(d.pop("spent", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_cbor_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cbor_hex = _parse_cbor_hex(d.pop("cborHex", UNSET))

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
