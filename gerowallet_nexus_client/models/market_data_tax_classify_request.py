from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        stake_address (None | str | Unset):
        flows (list[MarketDataTaxFlow] | None | Unset):
    """

    stake_address: None | str | Unset = UNSET
    flows: list[MarketDataTaxFlow] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        flows: list[dict[str, Any]] | None | Unset
        if isinstance(self.flows, Unset):
            flows = UNSET
        elif isinstance(self.flows, list):
            flows = []
            for flows_type_0_item_data in self.flows:
                flows_type_0_item = flows_type_0_item_data.to_dict()
                flows.append(flows_type_0_item)

        else:
            flows = self.flows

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

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_flows(data: object) -> list[MarketDataTaxFlow] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                flows_type_0 = []
                _flows_type_0 = data
                for flows_type_0_item_data in _flows_type_0:
                    flows_type_0_item = MarketDataTaxFlow.from_dict(flows_type_0_item_data)

                    flows_type_0.append(flows_type_0_item)

                return flows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataTaxFlow] | None | Unset, data)

        flows = _parse_flows(d.pop("flows", UNSET))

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
