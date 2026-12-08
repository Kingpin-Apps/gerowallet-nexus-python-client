from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pool_delegator_dto import PoolDelegatorDto


T = TypeVar("T", bound="PoolDelegatorPageDto")


@_attrs_define
class PoolDelegatorPageDto:
    """Paged pool delegators, current-first with a stake-snapshot fallback

    Attributes:
        epoch (int | Unset): Live: the current epoch the figures are as of. Snapshot: the stake snapshot epoch every row
            was read from Example: 651.
        live (bool | Unset): true: the pool's current delegators, each with its current delegated stake (UTxO +
            unwithdrawn rewards); on mainnet refreshed about every 2 hours by the chain-data sidecar, on preview and preprod
            read from yaci-store at request time. false: the epoch stake snapshot named by epoch
        data (list[PoolDelegatorDto] | Unset): Delegating accounts, ordered by stake address
        next_cursor (str | Unset): Opaque cursor for the next page; absent when the pool's delegators are exhausted
    """

    epoch: int | Unset = UNSET
    live: bool | Unset = UNSET
    data: list[PoolDelegatorDto] | Unset = UNSET
    next_cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        live = self.live

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if live is not UNSET:
            field_dict["live"] = live
        if data is not UNSET:
            field_dict["data"] = data
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pool_delegator_dto import PoolDelegatorDto

        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        live = d.pop("live", UNSET)

        _data = d.pop("data", UNSET)
        data: list[PoolDelegatorDto] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = PoolDelegatorDto.from_dict(data_item_data)

                data.append(data_item)

        next_cursor = d.pop("nextCursor", UNSET)

        pool_delegator_page_dto = cls(
            epoch=epoch,
            live=live,
            data=data,
            next_cursor=next_cursor,
        )

        pool_delegator_page_dto.additional_properties = d
        return pool_delegator_page_dto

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
