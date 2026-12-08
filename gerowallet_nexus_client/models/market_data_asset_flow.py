from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        asset_id (str | Unset):
        buy_volume_ada (float | Unset):
        sell_volume_ada (float | Unset):
        net_flow_ada (float | Unset):
        buys (int | Unset):
        sells (int | Unset):
        buyers (int | Unset):
        sellers (int | Unset):
        by_size (list[MarketDataFlowBucket] | Unset):
    """

    asset_id: str | Unset = UNSET
    buy_volume_ada: float | Unset = UNSET
    sell_volume_ada: float | Unset = UNSET
    net_flow_ada: float | Unset = UNSET
    buys: int | Unset = UNSET
    sells: int | Unset = UNSET
    buyers: int | Unset = UNSET
    sellers: int | Unset = UNSET
    by_size: list[MarketDataFlowBucket] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        buy_volume_ada = self.buy_volume_ada

        sell_volume_ada = self.sell_volume_ada

        net_flow_ada = self.net_flow_ada

        buys = self.buys

        sells = self.sells

        buyers = self.buyers

        sellers = self.sellers

        by_size: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.by_size, Unset):
            by_size = []
            for by_size_item_data in self.by_size:
                by_size_item = by_size_item_data.to_dict()
                by_size.append(by_size_item)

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
        asset_id = d.pop("assetId", UNSET)

        buy_volume_ada = d.pop("buyVolumeAda", UNSET)

        sell_volume_ada = d.pop("sellVolumeAda", UNSET)

        net_flow_ada = d.pop("netFlowAda", UNSET)

        buys = d.pop("buys", UNSET)

        sells = d.pop("sells", UNSET)

        buyers = d.pop("buyers", UNSET)

        sellers = d.pop("sellers", UNSET)

        _by_size = d.pop("bySize", UNSET)
        by_size: list[MarketDataFlowBucket] | Unset = UNSET
        if _by_size is not UNSET:
            by_size = []
            for by_size_item_data in _by_size:
                by_size_item = MarketDataFlowBucket.from_dict(by_size_item_data)

                by_size.append(by_size_item)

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
