from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_asset_dto import AccountAssetDto
    from ..models.inline_datum import InlineDatum
    from ..models.reference_script import ReferenceScript


T = TypeVar("T", bound="AccountUtxoDto")


@_attrs_define
class AccountUtxoDto:
    """
    Attributes:
        tx_hash (None | str | Unset):
        tx_index (int | None | Unset):
        address (None | str | Unset):
        value (None | str | Unset):
        stake_address (None | str | Unset):
        payment_cred (None | str | Unset):
        epoch_no (int | None | Unset):
        block_height (int | None | Unset):
        block_time (int | None | Unset):
        datum_hash (None | str | Unset):
        inline_datum (InlineDatum | None | Unset):
        reference_script (None | ReferenceScript | Unset):
        asset_list (list[AccountAssetDto] | None | Unset):
        is_spent (bool | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    tx_index: int | None | Unset = UNSET
    address: None | str | Unset = UNSET
    value: None | str | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    payment_cred: None | str | Unset = UNSET
    epoch_no: int | None | Unset = UNSET
    block_height: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    datum_hash: None | str | Unset = UNSET
    inline_datum: InlineDatum | None | Unset = UNSET
    reference_script: None | ReferenceScript | Unset = UNSET
    asset_list: list[AccountAssetDto] | None | Unset = UNSET
    is_spent: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.inline_datum import InlineDatum
        from ..models.reference_script import ReferenceScript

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

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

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

        epoch_no: int | None | Unset
        if isinstance(self.epoch_no, Unset):
            epoch_no = UNSET
        else:
            epoch_no = self.epoch_no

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

        datum_hash: None | str | Unset
        if isinstance(self.datum_hash, Unset):
            datum_hash = UNSET
        else:
            datum_hash = self.datum_hash

        inline_datum: dict[str, Any] | None | Unset
        if isinstance(self.inline_datum, Unset):
            inline_datum = UNSET
        elif isinstance(self.inline_datum, InlineDatum):
            inline_datum = self.inline_datum.to_dict()
        else:
            inline_datum = self.inline_datum

        reference_script: dict[str, Any] | None | Unset
        if isinstance(self.reference_script, Unset):
            reference_script = UNSET
        elif isinstance(self.reference_script, ReferenceScript):
            reference_script = self.reference_script.to_dict()
        else:
            reference_script = self.reference_script

        asset_list: list[dict[str, Any]] | None | Unset
        if isinstance(self.asset_list, Unset):
            asset_list = UNSET
        elif isinstance(self.asset_list, list):
            asset_list = []
            for asset_list_type_0_item_data in self.asset_list:
                asset_list_type_0_item = asset_list_type_0_item_data.to_dict()
                asset_list.append(asset_list_type_0_item)

        else:
            asset_list = self.asset_list

        is_spent: bool | None | Unset
        if isinstance(self.is_spent, Unset):
            is_spent = UNSET
        else:
            is_spent = self.is_spent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if tx_index is not UNSET:
            field_dict["txIndex"] = tx_index
        if address is not UNSET:
            field_dict["address"] = address
        if value is not UNSET:
            field_dict["value"] = value
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if payment_cred is not UNSET:
            field_dict["paymentCred"] = payment_cred
        if epoch_no is not UNSET:
            field_dict["epochNo"] = epoch_no
        if block_height is not UNSET:
            field_dict["blockHeight"] = block_height
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if datum_hash is not UNSET:
            field_dict["datumHash"] = datum_hash
        if inline_datum is not UNSET:
            field_dict["inlineDatum"] = inline_datum
        if reference_script is not UNSET:
            field_dict["referenceScript"] = reference_script
        if asset_list is not UNSET:
            field_dict["assetList"] = asset_list
        if is_spent is not UNSET:
            field_dict["isSpent"] = is_spent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_asset_dto import AccountAssetDto
        from ..models.inline_datum import InlineDatum
        from ..models.reference_script import ReferenceScript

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

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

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

        def _parse_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_no = _parse_epoch_no(d.pop("epochNo", UNSET))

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

        def _parse_datum_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datum_hash = _parse_datum_hash(d.pop("datumHash", UNSET))

        def _parse_inline_datum(data: object) -> InlineDatum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inline_datum_type_0 = InlineDatum.from_dict(data)

                return inline_datum_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InlineDatum | None | Unset, data)

        inline_datum = _parse_inline_datum(d.pop("inlineDatum", UNSET))

        def _parse_reference_script(data: object) -> None | ReferenceScript | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reference_script_type_0 = ReferenceScript.from_dict(data)

                return reference_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReferenceScript | Unset, data)

        reference_script = _parse_reference_script(d.pop("referenceScript", UNSET))

        def _parse_asset_list(data: object) -> list[AccountAssetDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                asset_list_type_0 = []
                _asset_list_type_0 = data
                for asset_list_type_0_item_data in _asset_list_type_0:
                    asset_list_type_0_item = AccountAssetDto.from_dict(asset_list_type_0_item_data)

                    asset_list_type_0.append(asset_list_type_0_item)

                return asset_list_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AccountAssetDto] | None | Unset, data)

        asset_list = _parse_asset_list(d.pop("assetList", UNSET))

        def _parse_is_spent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_spent = _parse_is_spent(d.pop("isSpent", UNSET))

        account_utxo_dto = cls(
            tx_hash=tx_hash,
            tx_index=tx_index,
            address=address,
            value=value,
            stake_address=stake_address,
            payment_cred=payment_cred,
            epoch_no=epoch_no,
            block_height=block_height,
            block_time=block_time,
            datum_hash=datum_hash,
            inline_datum=inline_datum,
            reference_script=reference_script,
            asset_list=asset_list,
            is_spent=is_spent,
        )

        account_utxo_dto.additional_properties = d
        return account_utxo_dto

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
