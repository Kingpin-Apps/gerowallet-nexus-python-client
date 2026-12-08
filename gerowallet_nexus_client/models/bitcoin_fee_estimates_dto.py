from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bitcoin_fee_estimates_dto_estimates_type_0 import BitcoinFeeEstimatesDtoEstimatesType0


T = TypeVar("T", bound="BitcoinFeeEstimatesDto")


@_attrs_define
class BitcoinFeeEstimatesDto:
    """
    Attributes:
        estimates (BitcoinFeeEstimatesDtoEstimatesType0 | None | Unset):
    """

    estimates: BitcoinFeeEstimatesDtoEstimatesType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.bitcoin_fee_estimates_dto_estimates_type_0 import BitcoinFeeEstimatesDtoEstimatesType0

        estimates: dict[str, Any] | None | Unset
        if isinstance(self.estimates, Unset):
            estimates = UNSET
        elif isinstance(self.estimates, BitcoinFeeEstimatesDtoEstimatesType0):
            estimates = self.estimates.to_dict()
        else:
            estimates = self.estimates

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if estimates is not UNSET:
            field_dict["estimates"] = estimates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bitcoin_fee_estimates_dto_estimates_type_0 import BitcoinFeeEstimatesDtoEstimatesType0

        d = dict(src_dict)

        def _parse_estimates(data: object) -> BitcoinFeeEstimatesDtoEstimatesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimates_type_0 = BitcoinFeeEstimatesDtoEstimatesType0.from_dict(data)

                return estimates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BitcoinFeeEstimatesDtoEstimatesType0 | None | Unset, data)

        estimates = _parse_estimates(d.pop("estimates", UNSET))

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
