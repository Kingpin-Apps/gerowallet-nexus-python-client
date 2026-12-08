from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stats import Stats


T = TypeVar("T", bound="BitcoinAddressStatsDto")


@_attrs_define
class BitcoinAddressStatsDto:
    """Bitcoin address statistics

    Attributes:
        address (None | str | Unset): The queried address
        chain_stats (None | Stats | Unset): On-chain stats (confirmed)
        mempool_stats (None | Stats | Unset): Mempool stats (unconfirmed)
    """

    address: None | str | Unset = UNSET
    chain_stats: None | Stats | Unset = UNSET
    mempool_stats: None | Stats | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.stats import Stats

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        chain_stats: dict[str, Any] | None | Unset
        if isinstance(self.chain_stats, Unset):
            chain_stats = UNSET
        elif isinstance(self.chain_stats, Stats):
            chain_stats = self.chain_stats.to_dict()
        else:
            chain_stats = self.chain_stats

        mempool_stats: dict[str, Any] | None | Unset
        if isinstance(self.mempool_stats, Unset):
            mempool_stats = UNSET
        elif isinstance(self.mempool_stats, Stats):
            mempool_stats = self.mempool_stats.to_dict()
        else:
            mempool_stats = self.mempool_stats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if chain_stats is not UNSET:
            field_dict["chainStats"] = chain_stats
        if mempool_stats is not UNSET:
            field_dict["mempoolStats"] = mempool_stats

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stats import Stats

        d = dict(src_dict)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_chain_stats(data: object) -> None | Stats | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                chain_stats_type_0 = Stats.from_dict(data)

                return chain_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Stats | Unset, data)

        chain_stats = _parse_chain_stats(d.pop("chainStats", UNSET))

        def _parse_mempool_stats(data: object) -> None | Stats | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                mempool_stats_type_0 = Stats.from_dict(data)

                return mempool_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Stats | Unset, data)

        mempool_stats = _parse_mempool_stats(d.pop("mempoolStats", UNSET))

        bitcoin_address_stats_dto = cls(
            address=address,
            chain_stats=chain_stats,
            mempool_stats=mempool_stats,
        )

        bitcoin_address_stats_dto.additional_properties = d
        return bitcoin_address_stats_dto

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
