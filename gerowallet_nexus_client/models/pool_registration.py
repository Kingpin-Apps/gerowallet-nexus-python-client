from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.relay_ui_dto import RelayUiDto


T = TypeVar("T", bound="PoolRegistration")


@_attrs_define
class PoolRegistration:
    """
    Attributes:
        block_number (int | Unset):
        block_time (int | Unset):
        tx_hash (str | Unset):
        cert_index (int | Unset):
        tx_index (int | Unset):
        pool_id (str | Unset):
        vrf_key_hash (str | Unset):
        pledge (int | Unset):
        cost (int | Unset):
        margin (float | Unset):
        margin_numerator (int | Unset):
        margin_denominator (int | Unset):
        reward_account (str | Unset):
        pool_owners (list[str] | Unset):
        relays (list[RelayUiDto] | Unset):
        metadata_url (str | Unset):
        metadata_hash (str | Unset):
        epoch (int | Unset):
        slot (int | Unset):
        block_hash (str | Unset):
        pool_id_bech_32 (str | Unset):
    """

    block_number: int | Unset = UNSET
    block_time: int | Unset = UNSET
    tx_hash: str | Unset = UNSET
    cert_index: int | Unset = UNSET
    tx_index: int | Unset = UNSET
    pool_id: str | Unset = UNSET
    vrf_key_hash: str | Unset = UNSET
    pledge: int | Unset = UNSET
    cost: int | Unset = UNSET
    margin: float | Unset = UNSET
    margin_numerator: int | Unset = UNSET
    margin_denominator: int | Unset = UNSET
    reward_account: str | Unset = UNSET
    pool_owners: list[str] | Unset = UNSET
    relays: list[RelayUiDto] | Unset = UNSET
    metadata_url: str | Unset = UNSET
    metadata_hash: str | Unset = UNSET
    epoch: int | Unset = UNSET
    slot: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    pool_id_bech_32: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        block_number = self.block_number

        block_time = self.block_time

        tx_hash = self.tx_hash

        cert_index = self.cert_index

        tx_index = self.tx_index

        pool_id = self.pool_id

        vrf_key_hash = self.vrf_key_hash

        pledge = self.pledge

        cost = self.cost

        margin = self.margin

        margin_numerator = self.margin_numerator

        margin_denominator = self.margin_denominator

        reward_account = self.reward_account

        pool_owners: list[str] | Unset = UNSET
        if not isinstance(self.pool_owners, Unset):
            pool_owners = self.pool_owners

        relays: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.relays, Unset):
            relays = []
            for relays_item_data in self.relays:
                relays_item = relays_item_data.to_dict()
                relays.append(relays_item)

        metadata_url = self.metadata_url

        metadata_hash = self.metadata_hash

        epoch = self.epoch

        slot = self.slot

        block_hash = self.block_hash

        pool_id_bech_32 = self.pool_id_bech_32

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if cert_index is not UNSET:
            field_dict["certIndex"] = cert_index
        if tx_index is not UNSET:
            field_dict["txIndex"] = tx_index
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if vrf_key_hash is not UNSET:
            field_dict["vrfKeyHash"] = vrf_key_hash
        if pledge is not UNSET:
            field_dict["pledge"] = pledge
        if cost is not UNSET:
            field_dict["cost"] = cost
        if margin is not UNSET:
            field_dict["margin"] = margin
        if margin_numerator is not UNSET:
            field_dict["marginNumerator"] = margin_numerator
        if margin_denominator is not UNSET:
            field_dict["marginDenominator"] = margin_denominator
        if reward_account is not UNSET:
            field_dict["rewardAccount"] = reward_account
        if pool_owners is not UNSET:
            field_dict["poolOwners"] = pool_owners
        if relays is not UNSET:
            field_dict["relays"] = relays
        if metadata_url is not UNSET:
            field_dict["metadataUrl"] = metadata_url
        if metadata_hash is not UNSET:
            field_dict["metadataHash"] = metadata_hash
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if pool_id_bech_32 is not UNSET:
            field_dict["poolIdBech32"] = pool_id_bech_32

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.relay_ui_dto import RelayUiDto

        d = dict(src_dict)
        block_number = d.pop("blockNumber", UNSET)

        block_time = d.pop("blockTime", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        cert_index = d.pop("certIndex", UNSET)

        tx_index = d.pop("txIndex", UNSET)

        pool_id = d.pop("poolId", UNSET)

        vrf_key_hash = d.pop("vrfKeyHash", UNSET)

        pledge = d.pop("pledge", UNSET)

        cost = d.pop("cost", UNSET)

        margin = d.pop("margin", UNSET)

        margin_numerator = d.pop("marginNumerator", UNSET)

        margin_denominator = d.pop("marginDenominator", UNSET)

        reward_account = d.pop("rewardAccount", UNSET)

        pool_owners = cast(list[str], d.pop("poolOwners", UNSET))

        _relays = d.pop("relays", UNSET)
        relays: list[RelayUiDto] | Unset = UNSET
        if _relays is not UNSET:
            relays = []
            for relays_item_data in _relays:
                relays_item = RelayUiDto.from_dict(relays_item_data)

                relays.append(relays_item)

        metadata_url = d.pop("metadataUrl", UNSET)

        metadata_hash = d.pop("metadataHash", UNSET)

        epoch = d.pop("epoch", UNSET)

        slot = d.pop("slot", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        pool_id_bech_32 = d.pop("poolIdBech32", UNSET)

        pool_registration = cls(
            block_number=block_number,
            block_time=block_time,
            tx_hash=tx_hash,
            cert_index=cert_index,
            tx_index=tx_index,
            pool_id=pool_id,
            vrf_key_hash=vrf_key_hash,
            pledge=pledge,
            cost=cost,
            margin=margin,
            margin_numerator=margin_numerator,
            margin_denominator=margin_denominator,
            reward_account=reward_account,
            pool_owners=pool_owners,
            relays=relays,
            metadata_url=metadata_url,
            metadata_hash=metadata_hash,
            epoch=epoch,
            slot=slot,
            block_hash=block_hash,
            pool_id_bech_32=pool_id_bech_32,
        )

        pool_registration.additional_properties = d
        return pool_registration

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
