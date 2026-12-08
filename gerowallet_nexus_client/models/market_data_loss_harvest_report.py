from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        stake_address (None | str | Unset):
        cost_basis_method (None | str | Unset):
        total_unrealized_loss_ada (float | None | Unset):
        total_realized_if_sold_ada (float | None | Unset):
        tokens (list[MarketDataLossHarvestToken] | None | Unset):
    """

    stake_address: None | str | Unset = UNSET
    cost_basis_method: None | str | Unset = UNSET
    total_unrealized_loss_ada: float | None | Unset = UNSET
    total_realized_if_sold_ada: float | None | Unset = UNSET
    tokens: list[MarketDataLossHarvestToken] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        cost_basis_method: None | str | Unset
        if isinstance(self.cost_basis_method, Unset):
            cost_basis_method = UNSET
        else:
            cost_basis_method = self.cost_basis_method

        total_unrealized_loss_ada: float | None | Unset
        if isinstance(self.total_unrealized_loss_ada, Unset):
            total_unrealized_loss_ada = UNSET
        else:
            total_unrealized_loss_ada = self.total_unrealized_loss_ada

        total_realized_if_sold_ada: float | None | Unset
        if isinstance(self.total_realized_if_sold_ada, Unset):
            total_realized_if_sold_ada = UNSET
        else:
            total_realized_if_sold_ada = self.total_realized_if_sold_ada

        tokens: list[dict[str, Any]] | None | Unset
        if isinstance(self.tokens, Unset):
            tokens = UNSET
        elif isinstance(self.tokens, list):
            tokens = []
            for tokens_type_0_item_data in self.tokens:
                tokens_type_0_item = tokens_type_0_item_data.to_dict()
                tokens.append(tokens_type_0_item)

        else:
            tokens = self.tokens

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

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_cost_basis_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_basis_method = _parse_cost_basis_method(d.pop("costBasisMethod", UNSET))

        def _parse_total_unrealized_loss_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_unrealized_loss_ada = _parse_total_unrealized_loss_ada(d.pop("totalUnrealizedLossAda", UNSET))

        def _parse_total_realized_if_sold_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_realized_if_sold_ada = _parse_total_realized_if_sold_ada(d.pop("totalRealizedIfSoldAda", UNSET))

        def _parse_tokens(data: object) -> list[MarketDataLossHarvestToken] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tokens_type_0 = []
                _tokens_type_0 = data
                for tokens_type_0_item_data in _tokens_type_0:
                    tokens_type_0_item = MarketDataLossHarvestToken.from_dict(tokens_type_0_item_data)

                    tokens_type_0.append(tokens_type_0_item)

                return tokens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataLossHarvestToken] | None | Unset, data)

        tokens = _parse_tokens(d.pop("tokens", UNSET))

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
