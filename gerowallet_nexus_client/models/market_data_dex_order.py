from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_dex_order_closed_by import MarketDataDexOrderClosedBy
from ..models.market_data_dex_order_dex import MarketDataDexOrderDex
from ..models.market_data_dex_order_execution_type import MarketDataDexOrderExecutionType
from ..models.market_data_dex_order_order_type import MarketDataDexOrderOrderType
from ..models.market_data_dex_order_status import MarketDataDexOrderStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataDexOrder")


@_attrs_define
class MarketDataDexOrder:
    """
    Attributes:
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        dex (MarketDataDexOrderDex | Unset):
        order_type (MarketDataDexOrderOrderType | Unset):
        status (MarketDataDexOrderStatus | Unset):
        execution_type (MarketDataDexOrderExecutionType | Unset):
        offer_policy_id (None | str | Unset):
        offer_asset_name (None | str | Unset):
        offer_amount (int | None | Unset):
        request_policy_id (None | str | Unset):
        request_asset_name (None | str | Unset):
        request_amount (int | None | Unset):
        price (float | None | Unset):
        owner_pkh (None | str | Unset):
        destination_payment_pkh (None | str | Unset):
        owner_address (None | str | Unset):
        owner_stake_address (None | str | Unset):
        contract_address (None | str | Unset):
        slot (int | None | Unset):
        block_number (int | None | Unset):
        block_time (int | None | Unset):
        spent_tx_hash (None | str | Unset):
        spent_slot (int | None | Unset):
        spent_block_time (int | None | Unset):
        aggregator (None | str | Unset):
        closed_by (MarketDataDexOrderClosedBy | Unset):
        cancellable (bool | None | Unset):
    """

    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    dex: MarketDataDexOrderDex | Unset = UNSET
    order_type: MarketDataDexOrderOrderType | Unset = UNSET
    status: MarketDataDexOrderStatus | Unset = UNSET
    execution_type: MarketDataDexOrderExecutionType | Unset = UNSET
    offer_policy_id: None | str | Unset = UNSET
    offer_asset_name: None | str | Unset = UNSET
    offer_amount: int | None | Unset = UNSET
    request_policy_id: None | str | Unset = UNSET
    request_asset_name: None | str | Unset = UNSET
    request_amount: int | None | Unset = UNSET
    price: float | None | Unset = UNSET
    owner_pkh: None | str | Unset = UNSET
    destination_payment_pkh: None | str | Unset = UNSET
    owner_address: None | str | Unset = UNSET
    owner_stake_address: None | str | Unset = UNSET
    contract_address: None | str | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_number: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    spent_tx_hash: None | str | Unset = UNSET
    spent_slot: int | None | Unset = UNSET
    spent_block_time: int | None | Unset = UNSET
    aggregator: None | str | Unset = UNSET
    closed_by: MarketDataDexOrderClosedBy | Unset = UNSET
    cancellable: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        dex: str | Unset = UNSET
        if not isinstance(self.dex, Unset):
            dex = self.dex.value

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        execution_type: str | Unset = UNSET
        if not isinstance(self.execution_type, Unset):
            execution_type = self.execution_type.value

        offer_policy_id: None | str | Unset
        if isinstance(self.offer_policy_id, Unset):
            offer_policy_id = UNSET
        else:
            offer_policy_id = self.offer_policy_id

        offer_asset_name: None | str | Unset
        if isinstance(self.offer_asset_name, Unset):
            offer_asset_name = UNSET
        else:
            offer_asset_name = self.offer_asset_name

        offer_amount: int | None | Unset
        if isinstance(self.offer_amount, Unset):
            offer_amount = UNSET
        else:
            offer_amount = self.offer_amount

        request_policy_id: None | str | Unset
        if isinstance(self.request_policy_id, Unset):
            request_policy_id = UNSET
        else:
            request_policy_id = self.request_policy_id

        request_asset_name: None | str | Unset
        if isinstance(self.request_asset_name, Unset):
            request_asset_name = UNSET
        else:
            request_asset_name = self.request_asset_name

        request_amount: int | None | Unset
        if isinstance(self.request_amount, Unset):
            request_amount = UNSET
        else:
            request_amount = self.request_amount

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        owner_pkh: None | str | Unset
        if isinstance(self.owner_pkh, Unset):
            owner_pkh = UNSET
        else:
            owner_pkh = self.owner_pkh

        destination_payment_pkh: None | str | Unset
        if isinstance(self.destination_payment_pkh, Unset):
            destination_payment_pkh = UNSET
        else:
            destination_payment_pkh = self.destination_payment_pkh

        owner_address: None | str | Unset
        if isinstance(self.owner_address, Unset):
            owner_address = UNSET
        else:
            owner_address = self.owner_address

        owner_stake_address: None | str | Unset
        if isinstance(self.owner_stake_address, Unset):
            owner_stake_address = UNSET
        else:
            owner_stake_address = self.owner_stake_address

        contract_address: None | str | Unset
        if isinstance(self.contract_address, Unset):
            contract_address = UNSET
        else:
            contract_address = self.contract_address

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

        spent_tx_hash: None | str | Unset
        if isinstance(self.spent_tx_hash, Unset):
            spent_tx_hash = UNSET
        else:
            spent_tx_hash = self.spent_tx_hash

        spent_slot: int | None | Unset
        if isinstance(self.spent_slot, Unset):
            spent_slot = UNSET
        else:
            spent_slot = self.spent_slot

        spent_block_time: int | None | Unset
        if isinstance(self.spent_block_time, Unset):
            spent_block_time = UNSET
        else:
            spent_block_time = self.spent_block_time

        aggregator: None | str | Unset
        if isinstance(self.aggregator, Unset):
            aggregator = UNSET
        else:
            aggregator = self.aggregator

        closed_by: str | Unset = UNSET
        if not isinstance(self.closed_by, Unset):
            closed_by = self.closed_by.value

        cancellable: bool | None | Unset
        if isinstance(self.cancellable, Unset):
            cancellable = UNSET
        else:
            cancellable = self.cancellable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if dex is not UNSET:
            field_dict["dex"] = dex
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if status is not UNSET:
            field_dict["status"] = status
        if execution_type is not UNSET:
            field_dict["executionType"] = execution_type
        if offer_policy_id is not UNSET:
            field_dict["offerPolicyId"] = offer_policy_id
        if offer_asset_name is not UNSET:
            field_dict["offerAssetName"] = offer_asset_name
        if offer_amount is not UNSET:
            field_dict["offerAmount"] = offer_amount
        if request_policy_id is not UNSET:
            field_dict["requestPolicyId"] = request_policy_id
        if request_asset_name is not UNSET:
            field_dict["requestAssetName"] = request_asset_name
        if request_amount is not UNSET:
            field_dict["requestAmount"] = request_amount
        if price is not UNSET:
            field_dict["price"] = price
        if owner_pkh is not UNSET:
            field_dict["ownerPkh"] = owner_pkh
        if destination_payment_pkh is not UNSET:
            field_dict["destinationPaymentPkh"] = destination_payment_pkh
        if owner_address is not UNSET:
            field_dict["ownerAddress"] = owner_address
        if owner_stake_address is not UNSET:
            field_dict["ownerStakeAddress"] = owner_stake_address
        if contract_address is not UNSET:
            field_dict["contractAddress"] = contract_address
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if spent_tx_hash is not UNSET:
            field_dict["spentTxHash"] = spent_tx_hash
        if spent_slot is not UNSET:
            field_dict["spentSlot"] = spent_slot
        if spent_block_time is not UNSET:
            field_dict["spentBlockTime"] = spent_block_time
        if aggregator is not UNSET:
            field_dict["aggregator"] = aggregator
        if closed_by is not UNSET:
            field_dict["closedBy"] = closed_by
        if cancellable is not UNSET:
            field_dict["cancellable"] = cancellable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        _dex = d.pop("dex", UNSET)
        dex: MarketDataDexOrderDex | Unset
        if isinstance(_dex, Unset):
            dex = UNSET
        else:
            dex = MarketDataDexOrderDex(_dex)

        _order_type = d.pop("orderType", UNSET)
        order_type: MarketDataDexOrderOrderType | Unset
        if isinstance(_order_type, Unset):
            order_type = UNSET
        else:
            order_type = MarketDataDexOrderOrderType(_order_type)

        _status = d.pop("status", UNSET)
        status: MarketDataDexOrderStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = MarketDataDexOrderStatus(_status)

        _execution_type = d.pop("executionType", UNSET)
        execution_type: MarketDataDexOrderExecutionType | Unset
        if isinstance(_execution_type, Unset):
            execution_type = UNSET
        else:
            execution_type = MarketDataDexOrderExecutionType(_execution_type)

        def _parse_offer_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_policy_id = _parse_offer_policy_id(d.pop("offerPolicyId", UNSET))

        def _parse_offer_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_asset_name = _parse_offer_asset_name(d.pop("offerAssetName", UNSET))

        def _parse_offer_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offer_amount = _parse_offer_amount(d.pop("offerAmount", UNSET))

        def _parse_request_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_policy_id = _parse_request_policy_id(d.pop("requestPolicyId", UNSET))

        def _parse_request_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_asset_name = _parse_request_asset_name(d.pop("requestAssetName", UNSET))

        def _parse_request_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        request_amount = _parse_request_amount(d.pop("requestAmount", UNSET))

        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        def _parse_owner_pkh(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_pkh = _parse_owner_pkh(d.pop("ownerPkh", UNSET))

        def _parse_destination_payment_pkh(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_payment_pkh = _parse_destination_payment_pkh(d.pop("destinationPaymentPkh", UNSET))

        def _parse_owner_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_address = _parse_owner_address(d.pop("ownerAddress", UNSET))

        def _parse_owner_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_stake_address = _parse_owner_stake_address(d.pop("ownerStakeAddress", UNSET))

        def _parse_contract_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_address = _parse_contract_address(d.pop("contractAddress", UNSET))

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

        def _parse_spent_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        spent_tx_hash = _parse_spent_tx_hash(d.pop("spentTxHash", UNSET))

        def _parse_spent_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spent_slot = _parse_spent_slot(d.pop("spentSlot", UNSET))

        def _parse_spent_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spent_block_time = _parse_spent_block_time(d.pop("spentBlockTime", UNSET))

        def _parse_aggregator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aggregator = _parse_aggregator(d.pop("aggregator", UNSET))

        _closed_by = d.pop("closedBy", UNSET)
        closed_by: MarketDataDexOrderClosedBy | Unset
        if isinstance(_closed_by, Unset):
            closed_by = UNSET
        else:
            closed_by = MarketDataDexOrderClosedBy(_closed_by)

        def _parse_cancellable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        cancellable = _parse_cancellable(d.pop("cancellable", UNSET))

        market_data_dex_order = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            dex=dex,
            order_type=order_type,
            status=status,
            execution_type=execution_type,
            offer_policy_id=offer_policy_id,
            offer_asset_name=offer_asset_name,
            offer_amount=offer_amount,
            request_policy_id=request_policy_id,
            request_asset_name=request_asset_name,
            request_amount=request_amount,
            price=price,
            owner_pkh=owner_pkh,
            destination_payment_pkh=destination_payment_pkh,
            owner_address=owner_address,
            owner_stake_address=owner_stake_address,
            contract_address=contract_address,
            slot=slot,
            block_number=block_number,
            block_time=block_time,
            spent_tx_hash=spent_tx_hash,
            spent_slot=spent_slot,
            spent_block_time=spent_block_time,
            aggregator=aggregator,
            closed_by=closed_by,
            cancellable=cancellable,
        )

        market_data_dex_order.additional_properties = d
        return market_data_dex_order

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
