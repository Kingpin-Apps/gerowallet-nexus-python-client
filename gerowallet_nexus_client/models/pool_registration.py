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
        block_number (int | None | Unset):
        block_time (int | None | Unset):
        tx_hash (None | str | Unset):
        cert_index (int | None | Unset):
        tx_index (int | None | Unset):
        pool_id (None | str | Unset):
        vrf_key_hash (None | str | Unset):
        pledge (int | None | Unset):
        cost (int | None | Unset):
        margin (float | None | Unset):
        margin_numerator (int | None | Unset):
        margin_denominator (int | None | Unset):
        reward_account (None | str | Unset):
        pool_owners (list[str] | None | Unset):
        relays (list[RelayUiDto] | None | Unset):
        metadata_url (None | str | Unset):
        metadata_hash (None | str | Unset):
        epoch (int | None | Unset):
        slot (int | None | Unset):
        block_hash (None | str | Unset):
        pool_id_bech_32 (None | str | Unset):
    """

    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    cert_index: int | None | Unset = UNSET
    tx_index: int | None | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    vrf_key_hash: None | str | Unset = UNSET
    pledge: int | None | Unset = UNSET
    cost: int | None | Unset = UNSET
    margin: float | None | Unset = UNSET
    margin_numerator: int | None | Unset = UNSET
    margin_denominator: int | None | Unset = UNSET
    reward_account: None | str | Unset = UNSET
    pool_owners: list[str] | None | Unset = UNSET
    relays: list[RelayUiDto] | None | Unset = UNSET
    metadata_url: None | str | Unset = UNSET
    metadata_hash: None | str | Unset = UNSET
    epoch: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    pool_id_bech_32: None | str | Unset = UNSET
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

        cert_index: int | None | Unset
        if isinstance(self.cert_index, Unset):
            cert_index = UNSET
        else:
            cert_index = self.cert_index

        tx_index: int | None | Unset
        if isinstance(self.tx_index, Unset):
            tx_index = UNSET
        else:
            tx_index = self.tx_index

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        vrf_key_hash: None | str | Unset
        if isinstance(self.vrf_key_hash, Unset):
            vrf_key_hash = UNSET
        else:
            vrf_key_hash = self.vrf_key_hash

        pledge: int | None | Unset
        if isinstance(self.pledge, Unset):
            pledge = UNSET
        else:
            pledge = self.pledge

        cost: int | None | Unset
        if isinstance(self.cost, Unset):
            cost = UNSET
        else:
            cost = self.cost

        margin: float | None | Unset
        if isinstance(self.margin, Unset):
            margin = UNSET
        else:
            margin = self.margin

        margin_numerator: int | None | Unset
        if isinstance(self.margin_numerator, Unset):
            margin_numerator = UNSET
        else:
            margin_numerator = self.margin_numerator

        margin_denominator: int | None | Unset
        if isinstance(self.margin_denominator, Unset):
            margin_denominator = UNSET
        else:
            margin_denominator = self.margin_denominator

        reward_account: None | str | Unset
        if isinstance(self.reward_account, Unset):
            reward_account = UNSET
        else:
            reward_account = self.reward_account

        pool_owners: list[str] | None | Unset
        if isinstance(self.pool_owners, Unset):
            pool_owners = UNSET
        elif isinstance(self.pool_owners, list):
            pool_owners = self.pool_owners

        else:
            pool_owners = self.pool_owners

        relays: list[dict[str, Any]] | None | Unset
        if isinstance(self.relays, Unset):
            relays = UNSET
        elif isinstance(self.relays, list):
            relays = []
            for relays_type_0_item_data in self.relays:
                relays_type_0_item = relays_type_0_item_data.to_dict()
                relays.append(relays_type_0_item)

        else:
            relays = self.relays

        metadata_url: None | str | Unset
        if isinstance(self.metadata_url, Unset):
            metadata_url = UNSET
        else:
            metadata_url = self.metadata_url

        metadata_hash: None | str | Unset
        if isinstance(self.metadata_hash, Unset):
            metadata_hash = UNSET
        else:
            metadata_hash = self.metadata_hash

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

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

        pool_id_bech_32: None | str | Unset
        if isinstance(self.pool_id_bech_32, Unset):
            pool_id_bech_32 = UNSET
        else:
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

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("blockNumber", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_cert_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cert_index = _parse_cert_index(d.pop("certIndex", UNSET))

        def _parse_tx_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_index = _parse_tx_index(d.pop("txIndex", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        def _parse_vrf_key_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vrf_key_hash = _parse_vrf_key_hash(d.pop("vrfKeyHash", UNSET))

        def _parse_pledge(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pledge = _parse_pledge(d.pop("pledge", UNSET))

        def _parse_cost(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cost = _parse_cost(d.pop("cost", UNSET))

        def _parse_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin = _parse_margin(d.pop("margin", UNSET))

        def _parse_margin_numerator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_numerator = _parse_margin_numerator(d.pop("marginNumerator", UNSET))

        def _parse_margin_denominator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_denominator = _parse_margin_denominator(d.pop("marginDenominator", UNSET))

        def _parse_reward_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_account = _parse_reward_account(d.pop("rewardAccount", UNSET))

        def _parse_pool_owners(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pool_owners_type_0 = cast(list[str], data)

                return pool_owners_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        pool_owners = _parse_pool_owners(d.pop("poolOwners", UNSET))

        def _parse_relays(data: object) -> list[RelayUiDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                relays_type_0 = []
                _relays_type_0 = data
                for relays_type_0_item_data in _relays_type_0:
                    relays_type_0_item = RelayUiDto.from_dict(relays_type_0_item_data)

                    relays_type_0.append(relays_type_0_item)

                return relays_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RelayUiDto] | None | Unset, data)

        relays = _parse_relays(d.pop("relays", UNSET))

        def _parse_metadata_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metadata_url = _parse_metadata_url(d.pop("metadataUrl", UNSET))

        def _parse_metadata_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metadata_hash = _parse_metadata_hash(d.pop("metadataHash", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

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

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_pool_id_bech_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id_bech_32 = _parse_pool_id_bech_32(d.pop("poolIdBech32", UNSET))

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
