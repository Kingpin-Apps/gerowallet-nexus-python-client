from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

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
        tx_hash (str | Unset):
        output_index (int | Unset):
        dex (MarketDataDexOrderDex | Unset):
        order_type (MarketDataDexOrderOrderType | Unset):
        status (MarketDataDexOrderStatus | Unset):
        execution_type (MarketDataDexOrderExecutionType | Unset):
        offer_policy_id (str | Unset):
        offer_asset_name (str | Unset):
        offer_amount (int | Unset):
        request_policy_id (str | Unset):
        request_asset_name (str | Unset):
        request_amount (int | Unset):
        price (float | Unset):
        owner_pkh (str | Unset):
        destination_payment_pkh (str | Unset):
        owner_address (str | Unset):
        owner_stake_address (str | Unset):
        contract_address (str | Unset):
        slot (int | Unset):
        block_number (int | Unset):
        block_time (int | Unset):
        spent_tx_hash (str | Unset):
        spent_slot (int | Unset):
        spent_block_time (int | Unset):
        aggregator (str | Unset):
        closed_by (MarketDataDexOrderClosedBy | Unset):
        cancellable (bool | Unset):
    """

    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    dex: MarketDataDexOrderDex | Unset = UNSET
    order_type: MarketDataDexOrderOrderType | Unset = UNSET
    status: MarketDataDexOrderStatus | Unset = UNSET
    execution_type: MarketDataDexOrderExecutionType | Unset = UNSET
    offer_policy_id: str | Unset = UNSET
    offer_asset_name: str | Unset = UNSET
    offer_amount: int | Unset = UNSET
    request_policy_id: str | Unset = UNSET
    request_asset_name: str | Unset = UNSET
    request_amount: int | Unset = UNSET
    price: float | Unset = UNSET
    owner_pkh: str | Unset = UNSET
    destination_payment_pkh: str | Unset = UNSET
    owner_address: str | Unset = UNSET
    owner_stake_address: str | Unset = UNSET
    contract_address: str | Unset = UNSET
    slot: int | Unset = UNSET
    block_number: int | Unset = UNSET
    block_time: int | Unset = UNSET
    spent_tx_hash: str | Unset = UNSET
    spent_slot: int | Unset = UNSET
    spent_block_time: int | Unset = UNSET
    aggregator: str | Unset = UNSET
    closed_by: MarketDataDexOrderClosedBy | Unset = UNSET
    cancellable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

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

        offer_policy_id = self.offer_policy_id

        offer_asset_name = self.offer_asset_name

        offer_amount = self.offer_amount

        request_policy_id = self.request_policy_id

        request_asset_name = self.request_asset_name

        request_amount = self.request_amount

        price = self.price

        owner_pkh = self.owner_pkh

        destination_payment_pkh = self.destination_payment_pkh

        owner_address = self.owner_address

        owner_stake_address = self.owner_stake_address

        contract_address = self.contract_address

        slot = self.slot

        block_number = self.block_number

        block_time = self.block_time

        spent_tx_hash = self.spent_tx_hash

        spent_slot = self.spent_slot

        spent_block_time = self.spent_block_time

        aggregator = self.aggregator

        closed_by: str | Unset = UNSET
        if not isinstance(self.closed_by, Unset):
            closed_by = self.closed_by.value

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
        tx_hash = d.pop("txHash", UNSET)

        output_index = d.pop("outputIndex", UNSET)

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

        offer_policy_id = d.pop("offerPolicyId", UNSET)

        offer_asset_name = d.pop("offerAssetName", UNSET)

        offer_amount = d.pop("offerAmount", UNSET)

        request_policy_id = d.pop("requestPolicyId", UNSET)

        request_asset_name = d.pop("requestAssetName", UNSET)

        request_amount = d.pop("requestAmount", UNSET)

        price = d.pop("price", UNSET)

        owner_pkh = d.pop("ownerPkh", UNSET)

        destination_payment_pkh = d.pop("destinationPaymentPkh", UNSET)

        owner_address = d.pop("ownerAddress", UNSET)

        owner_stake_address = d.pop("ownerStakeAddress", UNSET)

        contract_address = d.pop("contractAddress", UNSET)

        slot = d.pop("slot", UNSET)

        block_number = d.pop("blockNumber", UNSET)

        block_time = d.pop("blockTime", UNSET)

        spent_tx_hash = d.pop("spentTxHash", UNSET)

        spent_slot = d.pop("spentSlot", UNSET)

        spent_block_time = d.pop("spentBlockTime", UNSET)

        aggregator = d.pop("aggregator", UNSET)

        _closed_by = d.pop("closedBy", UNSET)
        closed_by: MarketDataDexOrderClosedBy | Unset
        if isinstance(_closed_by, Unset):
            closed_by = UNSET
        else:
            closed_by = MarketDataDexOrderClosedBy(_closed_by)

        cancellable = d.pop("cancellable", UNSET)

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
