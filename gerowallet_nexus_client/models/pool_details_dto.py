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
        epoch (int | None | Unset):
        pledge (None | str | Unset):
        cost (None | str | Unset):
        margin (float | None | Unset):
        relays (list[RelayUiDto] | None | Unset):
        status (None | str | Unset):
        ros (float | None | Unset):
        extended_metadata (Any | None | Unset):
        pool_id (None | str | Unset):
        pool_hash (None | str | Unset):
        vrf_key_hash (None | str | Unset):
        reward_account (None | str | Unset):
        pool_owners (list[str] | None | Unset):
        metadata_url (None | str | Unset):
        metadata_hash (None | str | Unset):
        tx_hash (None | str | Unset):
        cert_index (int | None | Unset):
        retire_epoch (int | None | Unset):
    """

    epoch: int | None | Unset = UNSET
    pledge: None | str | Unset = UNSET
    cost: None | str | Unset = UNSET
    margin: float | None | Unset = UNSET
    relays: list[RelayUiDto] | None | Unset = UNSET
    status: None | str | Unset = UNSET
    ros: float | None | Unset = UNSET
    extended_metadata: Any | None | Unset = UNSET
    pool_id: None | str | Unset = UNSET
    pool_hash: None | str | Unset = UNSET
    vrf_key_hash: None | str | Unset = UNSET
    reward_account: None | str | Unset = UNSET
    pool_owners: list[str] | None | Unset = UNSET
    metadata_url: None | str | Unset = UNSET
    metadata_hash: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    cert_index: int | None | Unset = UNSET
    retire_epoch: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        pledge: None | str | Unset
        if isinstance(self.pledge, Unset):
            pledge = UNSET
        else:
            pledge = self.pledge

        cost: None | str | Unset
        if isinstance(self.cost, Unset):
            cost = UNSET
        else:
            cost = self.cost

        margin: float | None | Unset
        if isinstance(self.margin, Unset):
            margin = UNSET
        else:
            margin = self.margin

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        ros: float | None | Unset
        if isinstance(self.ros, Unset):
            ros = UNSET
        else:
            ros = self.ros

        extended_metadata: Any | None | Unset
        if isinstance(self.extended_metadata, Unset):
            extended_metadata = UNSET
        else:
            extended_metadata = self.extended_metadata

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        pool_hash: None | str | Unset
        if isinstance(self.pool_hash, Unset):
            pool_hash = UNSET
        else:
            pool_hash = self.pool_hash

        vrf_key_hash: None | str | Unset
        if isinstance(self.vrf_key_hash, Unset):
            vrf_key_hash = UNSET
        else:
            vrf_key_hash = self.vrf_key_hash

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

        retire_epoch: int | None | Unset
        if isinstance(self.retire_epoch, Unset):
            retire_epoch = UNSET
        else:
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

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_pledge(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pledge = _parse_pledge(d.pop("pledge", UNSET))

        def _parse_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost = _parse_cost(d.pop("cost", UNSET))

        def _parse_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin = _parse_margin(d.pop("margin", UNSET))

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

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_ros(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ros = _parse_ros(d.pop("ros", UNSET))

        def _parse_extended_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        extended_metadata = _parse_extended_metadata(d.pop("extendedMetadata", UNSET))

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("pool_id", UNSET))

        def _parse_pool_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_hash = _parse_pool_hash(d.pop("pool_hash", UNSET))

        def _parse_vrf_key_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vrf_key_hash = _parse_vrf_key_hash(d.pop("vrf_key_hash", UNSET))

        def _parse_reward_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_account = _parse_reward_account(d.pop("reward_account", UNSET))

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

        pool_owners = _parse_pool_owners(d.pop("pool_owners", UNSET))

        def _parse_metadata_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metadata_url = _parse_metadata_url(d.pop("metadata_url", UNSET))

        def _parse_metadata_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metadata_hash = _parse_metadata_hash(d.pop("metadata_hash", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("tx_hash", UNSET))

        def _parse_cert_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cert_index = _parse_cert_index(d.pop("cert_index", UNSET))

        def _parse_retire_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retire_epoch = _parse_retire_epoch(d.pop("retire_epoch", UNSET))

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
