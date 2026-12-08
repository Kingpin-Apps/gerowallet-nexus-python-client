from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        out_refs (list[MarketDataOutRefDto] | None | Unset):
    """

    out_refs: list[MarketDataOutRefDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        out_refs: list[dict[str, Any]] | None | Unset
        if isinstance(self.out_refs, Unset):
            out_refs = UNSET
        elif isinstance(self.out_refs, list):
            out_refs = []
            for out_refs_type_0_item_data in self.out_refs:
                out_refs_type_0_item = out_refs_type_0_item_data.to_dict()
                out_refs.append(out_refs_type_0_item)

        else:
            out_refs = self.out_refs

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

        def _parse_out_refs(data: object) -> list[MarketDataOutRefDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                out_refs_type_0 = []
                _out_refs_type_0 = data
                for out_refs_type_0_item_data in _out_refs_type_0:
                    out_refs_type_0_item = MarketDataOutRefDto.from_dict(out_refs_type_0_item_data)

                    out_refs_type_0.append(out_refs_type_0_item)

                return out_refs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataOutRefDto] | None | Unset, data)

        out_refs = _parse_out_refs(d.pop("outRefs", UNSET))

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
