from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bitcoin_fee_estimates_dto_estimates import BitcoinFeeEstimatesDtoEstimates


T = TypeVar("T", bound="BitcoinFeeEstimatesDto")


@_attrs_define
class BitcoinFeeEstimatesDto:
    """
    Attributes:
        estimates (BitcoinFeeEstimatesDtoEstimates | Unset):
    """

    estimates: BitcoinFeeEstimatesDtoEstimates | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        estimates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.estimates, Unset):
            estimates = self.estimates.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if estimates is not UNSET:
            field_dict["estimates"] = estimates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bitcoin_fee_estimates_dto_estimates import BitcoinFeeEstimatesDtoEstimates

        d = dict(src_dict)
        _estimates = d.pop("estimates", UNSET)
        estimates: BitcoinFeeEstimatesDtoEstimates | Unset
        if isinstance(_estimates, Unset):
            estimates = UNSET
        else:
            estimates = BitcoinFeeEstimatesDtoEstimates.from_dict(_estimates)

        bitcoin_fee_estimates_dto = cls(
            estimates=estimates,
        )

        bitcoin_fee_estimates_dto.additional_properties = d
        return bitcoin_fee_estimates_dto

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
