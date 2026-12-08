from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_bucket import FeeBucket


T = TypeVar("T", bound="BitcoinMempoolInfoDto")


@_attrs_define
class BitcoinMempoolInfoDto:
    """
    Attributes:
        count (int | Unset):
        vsize (int | Unset):
        total_fee (int | Unset):
        fee_histogram (list[FeeBucket] | Unset):
    """

    count: int | Unset = UNSET
    vsize: int | Unset = UNSET
    total_fee: int | Unset = UNSET
    fee_histogram: list[FeeBucket] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        vsize = self.vsize

        total_fee = self.total_fee

        fee_histogram: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fee_histogram, Unset):
            fee_histogram = []
            for fee_histogram_item_data in self.fee_histogram:
                fee_histogram_item = fee_histogram_item_data.to_dict()
                fee_histogram.append(fee_histogram_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if vsize is not UNSET:
            field_dict["vsize"] = vsize
        if total_fee is not UNSET:
            field_dict["totalFee"] = total_fee
        if fee_histogram is not UNSET:
            field_dict["feeHistogram"] = fee_histogram

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_bucket import FeeBucket

        d = dict(src_dict)
        count = d.pop("count", UNSET)

        vsize = d.pop("vsize", UNSET)

        total_fee = d.pop("totalFee", UNSET)

        _fee_histogram = d.pop("feeHistogram", UNSET)
        fee_histogram: list[FeeBucket] | Unset = UNSET
        if _fee_histogram is not UNSET:
            fee_histogram = []
            for fee_histogram_item_data in _fee_histogram:
                fee_histogram_item = FeeBucket.from_dict(fee_histogram_item_data)

                fee_histogram.append(fee_histogram_item)

        bitcoin_mempool_info_dto = cls(
            count=count,
            vsize=vsize,
            total_fee=total_fee,
            fee_histogram=fee_histogram,
        )

        bitcoin_mempool_info_dto.additional_properties = d
        return bitcoin_mempool_info_dto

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
