from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        tx_hash (str | Unset):
        tx_index (int | Unset):
        address (str | Unset):
        value (str | Unset):
        stake_address (str | Unset):
        payment_cred (str | Unset):
        epoch_no (int | Unset):
        block_height (int | Unset):
        block_time (int | Unset):
        datum_hash (str | Unset):
        inline_datum (InlineDatum | Unset):
        reference_script (ReferenceScript | Unset): CIP-33 reference script carried by the UTxO, encoded identically
            whichever provider served it. `bytes` is the script exactly as the ledger hashes it, so blake2b-224(language tag
            || bytes) equals `hash`.
        asset_list (list[AccountAssetDto] | Unset):
        is_spent (bool | Unset):
    """

    tx_hash: str | Unset = UNSET
    tx_index: int | Unset = UNSET
    address: str | Unset = UNSET
    value: str | Unset = UNSET
    stake_address: str | Unset = UNSET
    payment_cred: str | Unset = UNSET
    epoch_no: int | Unset = UNSET
    block_height: int | Unset = UNSET
    block_time: int | Unset = UNSET
    datum_hash: str | Unset = UNSET
    inline_datum: InlineDatum | Unset = UNSET
    reference_script: ReferenceScript | Unset = UNSET
    asset_list: list[AccountAssetDto] | Unset = UNSET
    is_spent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        tx_index = self.tx_index

        address = self.address

        value = self.value

        stake_address = self.stake_address

        payment_cred = self.payment_cred

        epoch_no = self.epoch_no

        block_height = self.block_height

        block_time = self.block_time

        datum_hash = self.datum_hash

        inline_datum: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inline_datum, Unset):
            inline_datum = self.inline_datum.to_dict()

        reference_script: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reference_script, Unset):
            reference_script = self.reference_script.to_dict()

        asset_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.asset_list, Unset):
            asset_list = []
            for asset_list_item_data in self.asset_list:
                asset_list_item = asset_list_item_data.to_dict()
                asset_list.append(asset_list_item)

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
        tx_hash = d.pop("txHash", UNSET)

        tx_index = d.pop("txIndex", UNSET)

        address = d.pop("address", UNSET)

        value = d.pop("value", UNSET)

        stake_address = d.pop("stakeAddress", UNSET)

        payment_cred = d.pop("paymentCred", UNSET)

        epoch_no = d.pop("epochNo", UNSET)

        block_height = d.pop("blockHeight", UNSET)

        block_time = d.pop("blockTime", UNSET)

        datum_hash = d.pop("datumHash", UNSET)

        _inline_datum = d.pop("inlineDatum", UNSET)
        inline_datum: InlineDatum | Unset
        if isinstance(_inline_datum, Unset):
            inline_datum = UNSET
        else:
            inline_datum = InlineDatum.from_dict(_inline_datum)

        _reference_script = d.pop("referenceScript", UNSET)
        reference_script: ReferenceScript | Unset
        if isinstance(_reference_script, Unset):
            reference_script = UNSET
        else:
            reference_script = ReferenceScript.from_dict(_reference_script)

        _asset_list = d.pop("assetList", UNSET)
        asset_list: list[AccountAssetDto] | Unset = UNSET
        if _asset_list is not UNSET:
            asset_list = []
            for asset_list_item_data in _asset_list:
                asset_list_item = AccountAssetDto.from_dict(asset_list_item_data)

                asset_list.append(asset_list_item)

        is_spent = d.pop("isSpent", UNSET)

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
