from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Quote")


@_attrs_define
class Quote:
    """
    Attributes:
        quote_id (str | Unset):
        network (str | Unset):
        chain_id (int | Unset):
        block_number (int | Unset):
        block_hash (str | Unset):
        expires_at (str | Unset):
        gas_limit (str | Unset):
        max_fee_per_gas (str | Unset):
        max_priority_fee_per_gas (str | Unset):
        base_fee (str | Unset):
        execution_fee_cap (str | Unset):
        execution_fee_estimate (str | Unset):
        l_1_data_fee_estimate (str | Unset):
        l_1_data_fee_upper_bound (str | Unset):
        l_1_data_fee_reserve (str | Unset):
        total_reserve (str | Unset):
        total_estimate (str | Unset):
        candidate_hash (str | Unset):
    """

    quote_id: str | Unset = UNSET
    network: str | Unset = UNSET
    chain_id: int | Unset = UNSET
    block_number: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    expires_at: str | Unset = UNSET
    gas_limit: str | Unset = UNSET
    max_fee_per_gas: str | Unset = UNSET
    max_priority_fee_per_gas: str | Unset = UNSET
    base_fee: str | Unset = UNSET
    execution_fee_cap: str | Unset = UNSET
    execution_fee_estimate: str | Unset = UNSET
    l_1_data_fee_estimate: str | Unset = UNSET
    l_1_data_fee_upper_bound: str | Unset = UNSET
    l_1_data_fee_reserve: str | Unset = UNSET
    total_reserve: str | Unset = UNSET
    total_estimate: str | Unset = UNSET
    candidate_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quote_id = self.quote_id

        network = self.network

        chain_id = self.chain_id

        block_number = self.block_number

        block_hash = self.block_hash

        expires_at = self.expires_at

        gas_limit = self.gas_limit

        max_fee_per_gas = self.max_fee_per_gas

        max_priority_fee_per_gas = self.max_priority_fee_per_gas

        base_fee = self.base_fee

        execution_fee_cap = self.execution_fee_cap

        execution_fee_estimate = self.execution_fee_estimate

        l_1_data_fee_estimate = self.l_1_data_fee_estimate

        l_1_data_fee_upper_bound = self.l_1_data_fee_upper_bound

        l_1_data_fee_reserve = self.l_1_data_fee_reserve

        total_reserve = self.total_reserve

        total_estimate = self.total_estimate

        candidate_hash = self.candidate_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if quote_id is not UNSET:
            field_dict["quoteId"] = quote_id
        if network is not UNSET:
            field_dict["network"] = network
        if chain_id is not UNSET:
            field_dict["chainId"] = chain_id
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if gas_limit is not UNSET:
            field_dict["gasLimit"] = gas_limit
        if max_fee_per_gas is not UNSET:
            field_dict["maxFeePerGas"] = max_fee_per_gas
        if max_priority_fee_per_gas is not UNSET:
            field_dict["maxPriorityFeePerGas"] = max_priority_fee_per_gas
        if base_fee is not UNSET:
            field_dict["baseFee"] = base_fee
        if execution_fee_cap is not UNSET:
            field_dict["executionFeeCap"] = execution_fee_cap
        if execution_fee_estimate is not UNSET:
            field_dict["executionFeeEstimate"] = execution_fee_estimate
        if l_1_data_fee_estimate is not UNSET:
            field_dict["l1DataFeeEstimate"] = l_1_data_fee_estimate
        if l_1_data_fee_upper_bound is not UNSET:
            field_dict["l1DataFeeUpperBound"] = l_1_data_fee_upper_bound
        if l_1_data_fee_reserve is not UNSET:
            field_dict["l1DataFeeReserve"] = l_1_data_fee_reserve
        if total_reserve is not UNSET:
            field_dict["totalReserve"] = total_reserve
        if total_estimate is not UNSET:
            field_dict["totalEstimate"] = total_estimate
        if candidate_hash is not UNSET:
            field_dict["candidateHash"] = candidate_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quote_id = d.pop("quoteId", UNSET)

        network = d.pop("network", UNSET)

        chain_id = d.pop("chainId", UNSET)

        block_number = d.pop("blockNumber", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        expires_at = d.pop("expiresAt", UNSET)

        gas_limit = d.pop("gasLimit", UNSET)

        max_fee_per_gas = d.pop("maxFeePerGas", UNSET)

        max_priority_fee_per_gas = d.pop("maxPriorityFeePerGas", UNSET)

        base_fee = d.pop("baseFee", UNSET)

        execution_fee_cap = d.pop("executionFeeCap", UNSET)

        execution_fee_estimate = d.pop("executionFeeEstimate", UNSET)

        l_1_data_fee_estimate = d.pop("l1DataFeeEstimate", UNSET)

        l_1_data_fee_upper_bound = d.pop("l1DataFeeUpperBound", UNSET)

        l_1_data_fee_reserve = d.pop("l1DataFeeReserve", UNSET)

        total_reserve = d.pop("totalReserve", UNSET)

        total_estimate = d.pop("totalEstimate", UNSET)

        candidate_hash = d.pop("candidateHash", UNSET)

        quote = cls(
            quote_id=quote_id,
            network=network,
            chain_id=chain_id,
            block_number=block_number,
            block_hash=block_hash,
            expires_at=expires_at,
            gas_limit=gas_limit,
            max_fee_per_gas=max_fee_per_gas,
            max_priority_fee_per_gas=max_priority_fee_per_gas,
            base_fee=base_fee,
            execution_fee_cap=execution_fee_cap,
            execution_fee_estimate=execution_fee_estimate,
            l_1_data_fee_estimate=l_1_data_fee_estimate,
            l_1_data_fee_upper_bound=l_1_data_fee_upper_bound,
            l_1_data_fee_reserve=l_1_data_fee_reserve,
            total_reserve=total_reserve,
            total_estimate=total_estimate,
            candidate_hash=candidate_hash,
        )

        quote.additional_properties = d
        return quote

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
