from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        address (str | Unset): The queried address
        chain_stats (Stats | Unset): Funded / spent counters for an address
        mempool_stats (Stats | Unset): Funded / spent counters for an address
    """

    address: str | Unset = UNSET
    chain_stats: Stats | Unset = UNSET
    mempool_stats: Stats | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        chain_stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chain_stats, Unset):
            chain_stats = self.chain_stats.to_dict()

        mempool_stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mempool_stats, Unset):
            mempool_stats = self.mempool_stats.to_dict()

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
        address = d.pop("address", UNSET)

        _chain_stats = d.pop("chainStats", UNSET)
        chain_stats: Stats | Unset
        if isinstance(_chain_stats, Unset):
            chain_stats = UNSET
        else:
            chain_stats = Stats.from_dict(_chain_stats)

        _mempool_stats = d.pop("mempoolStats", UNSET)
        mempool_stats: Stats | Unset
        if isinstance(_mempool_stats, Unset):
            mempool_stats = UNSET
        else:
            mempool_stats = Stats.from_dict(_mempool_stats)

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
