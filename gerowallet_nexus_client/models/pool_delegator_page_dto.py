from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        epoch (int | None | Unset): Live: the current epoch the figures are as of. Snapshot: the stake snapshot epoch
            every row was read from Example: 651.
        live (bool | None | Unset): true: the pool's current delegators, each with its current delegated stake (UTxO +
            unwithdrawn rewards); on mainnet refreshed about every 2 hours by the chain-data sidecar, on preview and preprod
            read from yaci-store at request time. false: the epoch stake snapshot named by epoch
        data (list[PoolDelegatorDto] | None | Unset): Delegating accounts, ordered by stake address
        next_cursor (None | str | Unset): Opaque cursor for the next page; absent when the pool's delegators are
            exhausted
    """

    epoch: int | None | Unset = UNSET
    live: bool | None | Unset = UNSET
    data: list[PoolDelegatorDto] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        live: bool | None | Unset
        if isinstance(self.live, Unset):
            live = UNSET
        else:
            live = self.live

        data: list[dict[str, Any]] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, list):
            data = []
            for data_type_0_item_data in self.data:
                data_type_0_item = data_type_0_item_data.to_dict()
                data.append(data_type_0_item)

        else:
            data = self.data

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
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

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_live(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        live = _parse_live(d.pop("live", UNSET))

        def _parse_data(data: object) -> list[PoolDelegatorDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_type_0 = []
                _data_type_0 = data
                for data_type_0_item_data in _data_type_0:
                    data_type_0_item = PoolDelegatorDto.from_dict(data_type_0_item_data)

                    data_type_0.append(data_type_0_item)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PoolDelegatorDto] | None | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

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
