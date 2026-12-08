from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.relay_ui_dto import RelayUiDto


T = TypeVar("T", bound="PoolDetailsDto")


@_attrs_define
class PoolDetailsDto:
    """
    Attributes:
        epoch (int | Unset):
        pledge (str | Unset):
        cost (str | Unset):
        margin (float | Unset):
        relays (list[RelayUiDto] | Unset):
        status (str | Unset):
        ros (float | Unset):
        extended_metadata (Any | Unset):
        pool_id (str | Unset):
        pool_hash (str | Unset):
        vrf_key_hash (str | Unset):
        reward_account (str | Unset):
        pool_owners (list[str] | Unset):
        metadata_url (str | Unset):
        metadata_hash (str | Unset):
        tx_hash (str | Unset):
        cert_index (int | Unset):
        retire_epoch (int | Unset):
    """

    epoch: int | Unset = UNSET
    pledge: str | Unset = UNSET
    cost: str | Unset = UNSET
    margin: float | Unset = UNSET
    relays: list[RelayUiDto] | Unset = UNSET
    status: str | Unset = UNSET
    ros: float | Unset = UNSET
    extended_metadata: Any | Unset = UNSET
    pool_id: str | Unset = UNSET
    pool_hash: str | Unset = UNSET
    vrf_key_hash: str | Unset = UNSET
    reward_account: str | Unset = UNSET
    pool_owners: list[str] | Unset = UNSET
    metadata_url: str | Unset = UNSET
    metadata_hash: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    cert_index: int | Unset = UNSET
    retire_epoch: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        pledge = self.pledge

        cost = self.cost

        margin = self.margin

        relays: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.relays, Unset):
            relays = []
            for relays_item_data in self.relays:
                relays_item = relays_item_data.to_dict()
                relays.append(relays_item)

        status = self.status

        ros = self.ros

        extended_metadata = self.extended_metadata

        pool_id = self.pool_id

        pool_hash = self.pool_hash

        vrf_key_hash = self.vrf_key_hash

        reward_account = self.reward_account

        pool_owners: list[str] | Unset = UNSET
        if not isinstance(self.pool_owners, Unset):
            pool_owners = self.pool_owners

        metadata_url = self.metadata_url

        metadata_hash = self.metadata_hash

        tx_hash = self.tx_hash

        cert_index = self.cert_index

        retire_epoch = self.retire_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if pledge is not UNSET:
            field_dict["pledge"] = pledge
        if cost is not UNSET:
            field_dict["cost"] = cost
        if margin is not UNSET:
            field_dict["margin"] = margin
        if relays is not UNSET:
            field_dict["relays"] = relays
        if status is not UNSET:
            field_dict["status"] = status
        if ros is not UNSET:
            field_dict["ros"] = ros
        if extended_metadata is not UNSET:
            field_dict["extendedMetadata"] = extended_metadata
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if pool_hash is not UNSET:
            field_dict["pool_hash"] = pool_hash
        if vrf_key_hash is not UNSET:
            field_dict["vrf_key_hash"] = vrf_key_hash
        if reward_account is not UNSET:
            field_dict["reward_account"] = reward_account
        if pool_owners is not UNSET:
            field_dict["pool_owners"] = pool_owners
        if metadata_url is not UNSET:
            field_dict["metadata_url"] = metadata_url
        if metadata_hash is not UNSET:
            field_dict["metadata_hash"] = metadata_hash
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if cert_index is not UNSET:
            field_dict["cert_index"] = cert_index
        if retire_epoch is not UNSET:
            field_dict["retire_epoch"] = retire_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.relay_ui_dto import RelayUiDto

        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        pledge = d.pop("pledge", UNSET)

        cost = d.pop("cost", UNSET)

        margin = d.pop("margin", UNSET)

        _relays = d.pop("relays", UNSET)
        relays: list[RelayUiDto] | Unset = UNSET
        if _relays is not UNSET:
            relays = []
            for relays_item_data in _relays:
                relays_item = RelayUiDto.from_dict(relays_item_data)

                relays.append(relays_item)

        status = d.pop("status", UNSET)

        ros = d.pop("ros", UNSET)

        extended_metadata = d.pop("extendedMetadata", UNSET)

        pool_id = d.pop("pool_id", UNSET)

        pool_hash = d.pop("pool_hash", UNSET)

        vrf_key_hash = d.pop("vrf_key_hash", UNSET)

        reward_account = d.pop("reward_account", UNSET)

        pool_owners = cast(list[str], d.pop("pool_owners", UNSET))

        metadata_url = d.pop("metadata_url", UNSET)

        metadata_hash = d.pop("metadata_hash", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        cert_index = d.pop("cert_index", UNSET)

        retire_epoch = d.pop("retire_epoch", UNSET)

        pool_details_dto = cls(
            epoch=epoch,
            pledge=pledge,
            cost=cost,
            margin=margin,
            relays=relays,
            status=status,
            ros=ros,
            extended_metadata=extended_metadata,
            pool_id=pool_id,
            pool_hash=pool_hash,
            vrf_key_hash=vrf_key_hash,
            reward_account=reward_account,
            pool_owners=pool_owners,
            metadata_url=metadata_url,
            metadata_hash=metadata_hash,
            tx_hash=tx_hash,
            cert_index=cert_index,
            retire_epoch=retire_epoch,
        )

        pool_details_dto.additional_properties = d
        return pool_details_dto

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
