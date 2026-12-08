from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trade_dto import TradeDto


T = TypeVar("T", bound="TradeListDto")


@_attrs_define
class TradeListDto:
    """
    Attributes:
        trades (list[TradeDto] | None | Unset):
    """

    trades: list[TradeDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trades: list[dict[str, Any]] | None | Unset
        if isinstance(self.trades, Unset):
            trades = UNSET
        elif isinstance(self.trades, list):
            trades = []
            for trades_type_0_item_data in self.trades:
                trades_type_0_item = trades_type_0_item_data.to_dict()
                trades.append(trades_type_0_item)

        else:
            trades = self.trades

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if trades is not UNSET:
            field_dict["trades"] = trades

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trade_dto import TradeDto

        d = dict(src_dict)

        def _parse_trades(data: object) -> list[TradeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trades_type_0 = []
                _trades_type_0 = data
                for trades_type_0_item_data in _trades_type_0:
                    trades_type_0_item = TradeDto.from_dict(trades_type_0_item_data)

                    trades_type_0.append(trades_type_0_item)

                return trades_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TradeDto] | None | Unset, data)

        trades = _parse_trades(d.pop("trades", UNSET))

        trade_list_dto = cls(
            trades=trades,
        )

        trade_list_dto.additional_properties = d
        return trade_list_dto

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
