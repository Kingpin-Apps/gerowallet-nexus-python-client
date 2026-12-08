from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_loss_harvest_token import MarketDataLossHarvestToken


T = TypeVar("T", bound="MarketDataLossHarvestReport")


@_attrs_define
class MarketDataLossHarvestReport:
    """Held lots below their cost at today's price, biggest loss first. A preview, not tax advice.

    Attributes:
        stake_address (str | Unset):
        cost_basis_method (str | Unset):
        total_unrealized_loss_ada (float | Unset):
        total_realized_if_sold_ada (float | Unset):
        tokens (list[MarketDataLossHarvestToken] | Unset):
    """

    stake_address: str | Unset = UNSET
    cost_basis_method: str | Unset = UNSET
    total_unrealized_loss_ada: float | Unset = UNSET
    total_realized_if_sold_ada: float | Unset = UNSET
    tokens: list[MarketDataLossHarvestToken] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        cost_basis_method = self.cost_basis_method

        total_unrealized_loss_ada = self.total_unrealized_loss_ada

        total_realized_if_sold_ada = self.total_realized_if_sold_ada

        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if cost_basis_method is not UNSET:
            field_dict["costBasisMethod"] = cost_basis_method
        if total_unrealized_loss_ada is not UNSET:
            field_dict["totalUnrealizedLossAda"] = total_unrealized_loss_ada
        if total_realized_if_sold_ada is not UNSET:
            field_dict["totalRealizedIfSoldAda"] = total_realized_if_sold_ada
        if tokens is not UNSET:
            field_dict["tokens"] = tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_loss_harvest_token import MarketDataLossHarvestToken

        d = dict(src_dict)
        stake_address = d.pop("stakeAddress", UNSET)

        cost_basis_method = d.pop("costBasisMethod", UNSET)

        total_unrealized_loss_ada = d.pop("totalUnrealizedLossAda", UNSET)

        total_realized_if_sold_ada = d.pop("totalRealizedIfSoldAda", UNSET)

        _tokens = d.pop("tokens", UNSET)
        tokens: list[MarketDataLossHarvestToken] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = MarketDataLossHarvestToken.from_dict(tokens_item_data)

                tokens.append(tokens_item)

        market_data_loss_harvest_report = cls(
            stake_address=stake_address,
            cost_basis_method=cost_basis_method,
            total_unrealized_loss_ada=total_unrealized_loss_ada,
            total_realized_if_sold_ada=total_realized_if_sold_ada,
            tokens=tokens,
        )

        market_data_loss_harvest_report.additional_properties = d
        return market_data_loss_harvest_report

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
