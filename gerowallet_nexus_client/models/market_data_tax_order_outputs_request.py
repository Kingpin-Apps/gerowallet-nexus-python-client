from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_out_ref_dto import MarketDataOutRefDto


T = TypeVar("T", bound="MarketDataTaxOrderOutputsRequest")


@_attrs_define
class MarketDataTaxOrderOutputsRequest:
    """
    Attributes:
        out_refs (list[MarketDataOutRefDto] | Unset):
    """

    out_refs: list[MarketDataOutRefDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        out_refs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.out_refs, Unset):
            out_refs = []
            for out_refs_item_data in self.out_refs:
                out_refs_item = out_refs_item_data.to_dict()
                out_refs.append(out_refs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if out_refs is not UNSET:
            field_dict["outRefs"] = out_refs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_out_ref_dto import MarketDataOutRefDto

        d = dict(src_dict)
        _out_refs = d.pop("outRefs", UNSET)
        out_refs: list[MarketDataOutRefDto] | Unset = UNSET
        if _out_refs is not UNSET:
            out_refs = []
            for out_refs_item_data in _out_refs:
                out_refs_item = MarketDataOutRefDto.from_dict(out_refs_item_data)

                out_refs.append(out_refs_item)

        market_data_tax_order_outputs_request = cls(
            out_refs=out_refs,
        )

        market_data_tax_order_outputs_request.additional_properties = d
        return market_data_tax_order_outputs_request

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
