from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_liquidity_pool_dex import MarketDataLiquidityPoolDex
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_sundae_swap_v4_pool_state import MarketDataSundaeSwapV4PoolState


T = TypeVar("T", bound="MarketDataLiquidityPool")


@_attrs_define
class MarketDataLiquidityPool:
    """
    Attributes:
        pool_id (str | Unset):
        dex (MarketDataLiquidityPoolDex | Unset):
        token_a_policy_id (str | Unset):
        token_a_asset_name (str | Unset):
        token_a_reserve (int | Unset):
        token_b_policy_id (str | Unset):
        token_b_asset_name (str | Unset):
        token_b_reserve (int | Unset):
        lp_policy_id (str | Unset):
        lp_asset_name (str | Unset):
        lp_total_supply (int | Unset):
        price (float | Unset):
        tvl_ada (float | Unset):
        fee_percent (float | Unset):
        fee_a_percent (float | Unset):
        fee_b_percent (float | Unset):
        sundae_swap_v4_state (MarketDataSundaeSwapV4PoolState | Unset):
        tx_hash (str | Unset):
        output_index (int | Unset):
        address (str | Unset):
        slot (int | Unset):
        block_number (int | Unset):
        block_time (int | Unset):
        updated_at (datetime.datetime | Unset):
        display_price (float | Unset):
    """

    pool_id: str | Unset = UNSET
    dex: MarketDataLiquidityPoolDex | Unset = UNSET
    token_a_policy_id: str | Unset = UNSET
    token_a_asset_name: str | Unset = UNSET
    token_a_reserve: int | Unset = UNSET
    token_b_policy_id: str | Unset = UNSET
    token_b_asset_name: str | Unset = UNSET
    token_b_reserve: int | Unset = UNSET
    lp_policy_id: str | Unset = UNSET
    lp_asset_name: str | Unset = UNSET
    lp_total_supply: int | Unset = UNSET
    price: float | Unset = UNSET
    tvl_ada: float | Unset = UNSET
    fee_percent: float | Unset = UNSET
    fee_a_percent: float | Unset = UNSET
    fee_b_percent: float | Unset = UNSET
    sundae_swap_v4_state: MarketDataSundaeSwapV4PoolState | Unset = UNSET
    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    address: str | Unset = UNSET
    slot: int | Unset = UNSET
    block_number: int | Unset = UNSET
    block_time: int | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    display_price: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        token_a_policy_id = self.token_a_policy_id

        token_a_asset_name = self.token_a_asset_name

        token_a_reserve = self.token_a_reserve

        token_b_policy_id = self.token_b_policy_id

        token_b_asset_name = self.token_b_asset_name

        token_b_reserve = self.token_b_reserve

        lp_policy_id = self.lp_policy_id

        lp_asset_name = self.lp_asset_name

        lp_total_supply = self.lp_total_supply

        price = self.price

        tvl_ada = self.tvl_ada

        fee_percent = self.fee_percent

        fee_a_percent = self.fee_a_percent

        fee_b_percent = self.fee_b_percent

        sundae_swap_v4_state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sundae_swap_v4_state, Unset):
            sundae_swap_v4_state = self.sundae_swap_v4_state.to_dict()

        tx_hash = self.tx_hash

        output_index = self.output_index

        address = self.address

        slot = self.slot

        block_number = self.block_number

        block_time = self.block_time

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        display_price = self.display_price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["poolId"] = pool_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if token_a_policy_id is not UNSET:
            field_dict["tokenAPolicyId"] = token_a_policy_id
        if token_a_asset_name is not UNSET:
            field_dict["tokenAAssetName"] = token_a_asset_name
        if token_a_reserve is not UNSET:
            field_dict["tokenAReserve"] = token_a_reserve
        if token_b_policy_id is not UNSET:
            field_dict["tokenBPolicyId"] = token_b_policy_id
        if token_b_asset_name is not UNSET:
            field_dict["tokenBAssetName"] = token_b_asset_name
        if token_b_reserve is not UNSET:
            field_dict["tokenBReserve"] = token_b_reserve
        if lp_policy_id is not UNSET:
            field_dict["lpPolicyId"] = lp_policy_id
        if lp_asset_name is not UNSET:
            field_dict["lpAssetName"] = lp_asset_name
        if lp_total_supply is not UNSET:
            field_dict["lpTotalSupply"] = lp_total_supply
        if price is not UNSET:
            field_dict["price"] = price
        if tvl_ada is not UNSET:
            field_dict["tvlAda"] = tvl_ada
        if fee_percent is not UNSET:
            field_dict["feePercent"] = fee_percent
        if fee_a_percent is not UNSET:
            field_dict["feeAPercent"] = fee_a_percent
        if fee_b_percent is not UNSET:
            field_dict["feeBPercent"] = fee_b_percent
        if sundae_swap_v4_state is not UNSET:
            field_dict["sundaeSwapV4State"] = sundae_swap_v4_state
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if address is not UNSET:
            field_dict["address"] = address
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if display_price is not UNSET:
            field_dict["displayPrice"] = display_price

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_sundae_swap_v4_pool_state import MarketDataSundaeSwapV4PoolState

        d = dict(src_dict)
        pool_id = d.pop("poolId", UNSET)

        _dex = d.pop("dex", UNSET)
        dex: MarketDataLiquidityPoolDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataLiquidityPoolDex(_dex)

        token_a_policy_id = d.pop("tokenAPolicyId", UNSET)

        token_a_asset_name = d.pop("tokenAAssetName", UNSET)

        token_a_reserve = d.pop("tokenAReserve", UNSET)

        token_b_policy_id = d.pop("tokenBPolicyId", UNSET)

        token_b_asset_name = d.pop("tokenBAssetName", UNSET)

        token_b_reserve = d.pop("tokenBReserve", UNSET)

        lp_policy_id = d.pop("lpPolicyId", UNSET)

        lp_asset_name = d.pop("lpAssetName", UNSET)

        lp_total_supply = d.pop("lpTotalSupply", UNSET)

        price = d.pop("price", UNSET)

        tvl_ada = d.pop("tvlAda", UNSET)

        fee_percent = d.pop("feePercent", UNSET)

        fee_a_percent = d.pop("feeAPercent", UNSET)

        fee_b_percent = d.pop("feeBPercent", UNSET)

        _sundae_swap_v4_state = d.pop("sundaeSwapV4State", UNSET)
        sundae_swap_v4_state: MarketDataSundaeSwapV4PoolState | Unset
        if isinstance(_sundae_swap_v4_state, Unset):
            sundae_swap_v4_state = UNSET
        else:
            sundae_swap_v4_state = MarketDataSundaeSwapV4PoolState.from_dict(_sundae_swap_v4_state)

        tx_hash = d.pop("txHash", UNSET)

        output_index = d.pop("outputIndex", UNSET)

        address = d.pop("address", UNSET)

        slot = d.pop("slot", UNSET)

        block_number = d.pop("blockNumber", UNSET)

        block_time = d.pop("blockTime", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        display_price = d.pop("displayPrice", UNSET)

        market_data_liquidity_pool = cls(
            pool_id=pool_id,
            dex=dex,
            token_a_policy_id=token_a_policy_id,
            token_a_asset_name=token_a_asset_name,
            token_a_reserve=token_a_reserve,
            token_b_policy_id=token_b_policy_id,
            token_b_asset_name=token_b_asset_name,
            token_b_reserve=token_b_reserve,
            lp_policy_id=lp_policy_id,
            lp_asset_name=lp_asset_name,
            lp_total_supply=lp_total_supply,
            price=price,
            tvl_ada=tvl_ada,
            fee_percent=fee_percent,
            fee_a_percent=fee_a_percent,
            fee_b_percent=fee_b_percent,
            sundae_swap_v4_state=sundae_swap_v4_state,
            tx_hash=tx_hash,
            output_index=output_index,
            address=address,
            slot=slot,
            block_number=block_number,
            block_time=block_time,
            updated_at=updated_at,
            display_price=display_price,
        )

        market_data_liquidity_pool.additional_properties = d
        return market_data_liquidity_pool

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
