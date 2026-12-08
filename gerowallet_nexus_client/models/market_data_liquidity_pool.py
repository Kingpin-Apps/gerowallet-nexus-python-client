from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        pool_id (None | str | Unset):
        dex (MarketDataLiquidityPoolDex | Unset):
        token_a_policy_id (None | str | Unset):
        token_a_asset_name (None | str | Unset):
        token_a_reserve (int | None | Unset):
        token_b_policy_id (None | str | Unset):
        token_b_asset_name (None | str | Unset):
        token_b_reserve (int | None | Unset):
        lp_policy_id (None | str | Unset):
        lp_asset_name (None | str | Unset):
        lp_total_supply (int | None | Unset):
        price (float | None | Unset):
        tvl_ada (float | None | Unset):
        fee_percent (float | None | Unset):
        fee_a_percent (float | None | Unset):
        fee_b_percent (float | None | Unset):
        sundae_swap_v4_state (MarketDataSundaeSwapV4PoolState | None | Unset):
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        address (None | str | Unset):
        slot (int | None | Unset):
        block_number (int | None | Unset):
        block_time (int | None | Unset):
        updated_at (datetime.datetime | None | Unset):
        display_price (float | None | Unset):
    """

    pool_id: None | str | Unset = UNSET
    dex: MarketDataLiquidityPoolDex | Unset = UNSET
    token_a_policy_id: None | str | Unset = UNSET
    token_a_asset_name: None | str | Unset = UNSET
    token_a_reserve: int | None | Unset = UNSET
    token_b_policy_id: None | str | Unset = UNSET
    token_b_asset_name: None | str | Unset = UNSET
    token_b_reserve: int | None | Unset = UNSET
    lp_policy_id: None | str | Unset = UNSET
    lp_asset_name: None | str | Unset = UNSET
    lp_total_supply: int | None | Unset = UNSET
    price: float | None | Unset = UNSET
    tvl_ada: float | None | Unset = UNSET
    fee_percent: float | None | Unset = UNSET
    fee_a_percent: float | None | Unset = UNSET
    fee_b_percent: float | None | Unset = UNSET
    sundae_swap_v4_state: MarketDataSundaeSwapV4PoolState | None | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    address: None | str | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    display_price: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_sundae_swap_v4_pool_state import MarketDataSundaeSwapV4PoolState

        pool_id: None | str | Unset
        if isinstance(self.pool_id, Unset):
            pool_id = UNSET
        else:
            pool_id = self.pool_id

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        token_a_policy_id: None | str | Unset
        if isinstance(self.token_a_policy_id, Unset):
            token_a_policy_id = UNSET
        else:
            token_a_policy_id = self.token_a_policy_id

        token_a_asset_name: None | str | Unset
        if isinstance(self.token_a_asset_name, Unset):
            token_a_asset_name = UNSET
        else:
            token_a_asset_name = self.token_a_asset_name

        token_a_reserve: int | None | Unset
        if isinstance(self.token_a_reserve, Unset):
            token_a_reserve = UNSET
        else:
            token_a_reserve = self.token_a_reserve

        token_b_policy_id: None | str | Unset
        if isinstance(self.token_b_policy_id, Unset):
            token_b_policy_id = UNSET
        else:
            token_b_policy_id = self.token_b_policy_id

        token_b_asset_name: None | str | Unset
        if isinstance(self.token_b_asset_name, Unset):
            token_b_asset_name = UNSET
        else:
            token_b_asset_name = self.token_b_asset_name

        token_b_reserve: int | None | Unset
        if isinstance(self.token_b_reserve, Unset):
            token_b_reserve = UNSET
        else:
            token_b_reserve = self.token_b_reserve

        lp_policy_id: None | str | Unset
        if isinstance(self.lp_policy_id, Unset):
            lp_policy_id = UNSET
        else:
            lp_policy_id = self.lp_policy_id

        lp_asset_name: None | str | Unset
        if isinstance(self.lp_asset_name, Unset):
            lp_asset_name = UNSET
        else:
            lp_asset_name = self.lp_asset_name

        lp_total_supply: int | None | Unset
        if isinstance(self.lp_total_supply, Unset):
            lp_total_supply = UNSET
        else:
            lp_total_supply = self.lp_total_supply

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        tvl_ada: float | None | Unset
        if isinstance(self.tvl_ada, Unset):
            tvl_ada = UNSET
        else:
            tvl_ada = self.tvl_ada

        fee_percent: float | None | Unset
        if isinstance(self.fee_percent, Unset):
            fee_percent = UNSET
        else:
            fee_percent = self.fee_percent

        fee_a_percent: float | None | Unset
        if isinstance(self.fee_a_percent, Unset):
            fee_a_percent = UNSET
        else:
            fee_a_percent = self.fee_a_percent

        fee_b_percent: float | None | Unset
        if isinstance(self.fee_b_percent, Unset):
            fee_b_percent = UNSET
        else:
            fee_b_percent = self.fee_b_percent

        sundae_swap_v4_state: dict[str, Any] | None | Unset
        if isinstance(self.sundae_swap_v4_state, Unset):
            sundae_swap_v4_state = UNSET
        elif isinstance(self.sundae_swap_v4_state, MarketDataSundaeSwapV4PoolState):
            sundae_swap_v4_state = self.sundae_swap_v4_state.to_dict()
        else:
            sundae_swap_v4_state = self.sundae_swap_v4_state

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        block_number: int | None | Unset
        if isinstance(self.block_number, Unset):
            block_number = UNSET
        else:
            block_number = self.block_number

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        display_price: float | None | Unset
        if isinstance(self.display_price, Unset):
            display_price = UNSET
        else:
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

        def _parse_pool_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id = _parse_pool_id(d.pop("poolId", UNSET))

        _dex = d.pop("dex", UNSET)
        dex: MarketDataLiquidityPoolDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataLiquidityPoolDex(_dex)

        def _parse_token_a_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_a_policy_id = _parse_token_a_policy_id(d.pop("tokenAPolicyId", UNSET))

        def _parse_token_a_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_a_asset_name = _parse_token_a_asset_name(d.pop("tokenAAssetName", UNSET))

        def _parse_token_a_reserve(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        token_a_reserve = _parse_token_a_reserve(d.pop("tokenAReserve", UNSET))

        def _parse_token_b_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_b_policy_id = _parse_token_b_policy_id(d.pop("tokenBPolicyId", UNSET))

        def _parse_token_b_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_b_asset_name = _parse_token_b_asset_name(d.pop("tokenBAssetName", UNSET))

        def _parse_token_b_reserve(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        token_b_reserve = _parse_token_b_reserve(d.pop("tokenBReserve", UNSET))

        def _parse_lp_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lp_policy_id = _parse_lp_policy_id(d.pop("lpPolicyId", UNSET))

        def _parse_lp_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lp_asset_name = _parse_lp_asset_name(d.pop("lpAssetName", UNSET))

        def _parse_lp_total_supply(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lp_total_supply = _parse_lp_total_supply(d.pop("lpTotalSupply", UNSET))

        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        def _parse_tvl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl_ada = _parse_tvl_ada(d.pop("tvlAda", UNSET))

        def _parse_fee_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee_percent = _parse_fee_percent(d.pop("feePercent", UNSET))

        def _parse_fee_a_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee_a_percent = _parse_fee_a_percent(d.pop("feeAPercent", UNSET))

        def _parse_fee_b_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee_b_percent = _parse_fee_b_percent(d.pop("feeBPercent", UNSET))

        def _parse_sundae_swap_v4_state(data: object) -> MarketDataSundaeSwapV4PoolState | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sundae_swap_v4_state_type_0 = MarketDataSundaeSwapV4PoolState.from_dict(data)

                return sundae_swap_v4_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataSundaeSwapV4PoolState | None | Unset, data)

        sundae_swap_v4_state = _parse_sundae_swap_v4_state(d.pop("sundaeSwapV4State", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("outputIndex", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("blockNumber", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        def _parse_display_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        display_price = _parse_display_price(d.pop("displayPrice", UNSET))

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
