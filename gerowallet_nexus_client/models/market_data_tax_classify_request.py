from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_tax_flow import MarketDataTaxFlow


T = TypeVar("T", bound="MarketDataTaxClassifyRequest")


@_attrs_define
class MarketDataTaxClassifyRequest:
    """
    Attributes:
        stake_address (str | Unset):
        flows (list[MarketDataTaxFlow] | Unset):
    """

    stake_address: str | Unset = UNSET
    flows: list[MarketDataTaxFlow] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        flows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.flows, Unset):
            flows = []
            for flows_item_data in self.flows:
                flows_item = flows_item_data.to_dict()
                flows.append(flows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if flows is not UNSET:
            field_dict["flows"] = flows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_tax_flow import MarketDataTaxFlow

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        _flows = d.pop("flows", UNSET)
        flows: list[MarketDataTaxFlow] | Unset = UNSET
        if _flows is not UNSET:
            flows = []
            for flows_item_data in _flows:
                flows_item = MarketDataTaxFlow.from_dict(flows_item_data)

                flows.append(flows_item)

        market_data_tax_classify_request = cls(
            stake_address=stake_address,
            flows=flows,
        )

        market_data_tax_classify_request.additional_properties = d
        return market_data_tax_classify_request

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
