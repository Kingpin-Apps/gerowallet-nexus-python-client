from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        count (int | None | Unset):
        vsize (int | None | Unset):
        total_fee (int | None | Unset):
        fee_histogram (list[FeeBucket] | None | Unset):
    """

    count: int | None | Unset = UNSET
    vsize: int | None | Unset = UNSET
    total_fee: int | None | Unset = UNSET
    fee_histogram: list[FeeBucket] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count: int | None | Unset
        if isinstance(self.count, Unset):
            count = UNSET
        else:
            count = self.count

        vsize: int | None | Unset
        if isinstance(self.vsize, Unset):
            vsize = UNSET
        else:
            vsize = self.vsize

        total_fee: int | None | Unset
        if isinstance(self.total_fee, Unset):
            total_fee = UNSET
        else:
            total_fee = self.total_fee

        fee_histogram: list[dict[str, Any]] | None | Unset
        if isinstance(self.fee_histogram, Unset):
            fee_histogram = UNSET
        elif isinstance(self.fee_histogram, list):
            fee_histogram = []
            for fee_histogram_type_0_item_data in self.fee_histogram:
                fee_histogram_type_0_item = fee_histogram_type_0_item_data.to_dict()
                fee_histogram.append(fee_histogram_type_0_item)

        else:
            fee_histogram = self.fee_histogram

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

        def _parse_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        count = _parse_count(d.pop("count", UNSET))

        def _parse_vsize(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vsize = _parse_vsize(d.pop("vsize", UNSET))

        def _parse_total_fee(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_fee = _parse_total_fee(d.pop("totalFee", UNSET))

        def _parse_fee_histogram(data: object) -> list[FeeBucket] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fee_histogram_type_0 = []
                _fee_histogram_type_0 = data
                for fee_histogram_type_0_item_data in _fee_histogram_type_0:
                    fee_histogram_type_0_item = FeeBucket.from_dict(fee_histogram_type_0_item_data)

                    fee_histogram_type_0.append(fee_histogram_type_0_item)

                return fee_histogram_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FeeBucket] | None | Unset, data)

        fee_histogram = _parse_fee_histogram(d.pop("feeHistogram", UNSET))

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
