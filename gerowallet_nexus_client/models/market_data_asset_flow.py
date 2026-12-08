from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_flow_bucket import MarketDataFlowBucket


T = TypeVar("T", bound="MarketDataAssetFlow")


@_attrs_define
class MarketDataAssetFlow:
    """
    Attributes:
        asset_id (None | str | Unset):
        buy_volume_ada (float | None | Unset):
        sell_volume_ada (float | None | Unset):
        net_flow_ada (float | None | Unset):
        buys (int | None | Unset):
        sells (int | None | Unset):
        buyers (int | None | Unset):
        sellers (int | None | Unset):
        by_size (list[MarketDataFlowBucket] | None | Unset):
    """

    asset_id: None | str | Unset = UNSET
    buy_volume_ada: float | None | Unset = UNSET
    sell_volume_ada: float | None | Unset = UNSET
    net_flow_ada: float | None | Unset = UNSET
    buys: int | None | Unset = UNSET
    sells: int | None | Unset = UNSET
    buyers: int | None | Unset = UNSET
    sellers: int | None | Unset = UNSET
    by_size: list[MarketDataFlowBucket] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        else:
            asset_id = self.asset_id

        buy_volume_ada: float | None | Unset
        if isinstance(self.buy_volume_ada, Unset):
            buy_volume_ada = UNSET
        else:
            buy_volume_ada = self.buy_volume_ada

        sell_volume_ada: float | None | Unset
        if isinstance(self.sell_volume_ada, Unset):
            sell_volume_ada = UNSET
        else:
            sell_volume_ada = self.sell_volume_ada

        net_flow_ada: float | None | Unset
        if isinstance(self.net_flow_ada, Unset):
            net_flow_ada = UNSET
        else:
            net_flow_ada = self.net_flow_ada

        buys: int | None | Unset
        if isinstance(self.buys, Unset):
            buys = UNSET
        else:
            buys = self.buys

        sells: int | None | Unset
        if isinstance(self.sells, Unset):
            sells = UNSET
        else:
            sells = self.sells

        buyers: int | None | Unset
        if isinstance(self.buyers, Unset):
            buyers = UNSET
        else:
            buyers = self.buyers

        sellers: int | None | Unset
        if isinstance(self.sellers, Unset):
            sellers = UNSET
        else:
            sellers = self.sellers

        by_size: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_size, Unset):
            by_size = UNSET
        elif isinstance(self.by_size, list):
            by_size = []
            for by_size_type_0_item_data in self.by_size:
                by_size_type_0_item = by_size_type_0_item_data.to_dict()
                by_size.append(by_size_type_0_item)

        else:
            by_size = self.by_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if buy_volume_ada is not UNSET:
            field_dict["buyVolumeAda"] = buy_volume_ada
        if sell_volume_ada is not UNSET:
            field_dict["sellVolumeAda"] = sell_volume_ada
        if net_flow_ada is not UNSET:
            field_dict["netFlowAda"] = net_flow_ada
        if buys is not UNSET:
            field_dict["buys"] = buys
        if sells is not UNSET:
            field_dict["sells"] = sells
        if buyers is not UNSET:
            field_dict["buyers"] = buyers
        if sellers is not UNSET:
            field_dict["sellers"] = sellers
        if by_size is not UNSET:
            field_dict["bySize"] = by_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_flow_bucket import MarketDataFlowBucket

        d = dict(src_dict)

        def _parse_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_id = _parse_asset_id(d.pop("assetId", UNSET))

        def _parse_buy_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        buy_volume_ada = _parse_buy_volume_ada(d.pop("buyVolumeAda", UNSET))

        def _parse_sell_volume_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sell_volume_ada = _parse_sell_volume_ada(d.pop("sellVolumeAda", UNSET))

        def _parse_net_flow_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        net_flow_ada = _parse_net_flow_ada(d.pop("netFlowAda", UNSET))

        def _parse_buys(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        buys = _parse_buys(d.pop("buys", UNSET))

        def _parse_sells(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sells = _parse_sells(d.pop("sells", UNSET))

        def _parse_buyers(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        buyers = _parse_buyers(d.pop("buyers", UNSET))

        def _parse_sellers(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sellers = _parse_sellers(d.pop("sellers", UNSET))

        def _parse_by_size(data: object) -> list[MarketDataFlowBucket] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_size_type_0 = []
                _by_size_type_0 = data
                for by_size_type_0_item_data in _by_size_type_0:
                    by_size_type_0_item = MarketDataFlowBucket.from_dict(by_size_type_0_item_data)

                    by_size_type_0.append(by_size_type_0_item)

                return by_size_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataFlowBucket] | None | Unset, data)

        by_size = _parse_by_size(d.pop("bySize", UNSET))

        market_data_asset_flow = cls(
            asset_id=asset_id,
            buy_volume_ada=buy_volume_ada,
            sell_volume_ada=sell_volume_ada,
            net_flow_ada=net_flow_ada,
            buys=buys,
            sells=sells,
            buyers=buyers,
            sellers=sellers,
            by_size=by_size,
        )

        market_data_asset_flow.additional_properties = d
        return market_data_asset_flow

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
