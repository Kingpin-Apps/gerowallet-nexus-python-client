from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Quote")


@_attrs_define
class Quote:
    """
    Attributes:
        quote_id (None | str | Unset):
        network (None | str | Unset):
        chain_id (int | None | Unset):
        block_number (int | None | Unset):
        block_hash (None | str | Unset):
        expires_at (None | str | Unset):
        gas_limit (None | str | Unset):
        max_fee_per_gas (None | str | Unset):
        max_priority_fee_per_gas (None | str | Unset):
        base_fee (None | str | Unset):
        execution_fee_cap (None | str | Unset):
        execution_fee_estimate (None | str | Unset):
        l_1_data_fee_estimate (None | str | Unset):
        l_1_data_fee_upper_bound (None | str | Unset):
        l_1_data_fee_reserve (None | str | Unset):
        total_reserve (None | str | Unset):
        total_estimate (None | str | Unset):
        candidate_hash (None | str | Unset):
    """

    quote_id: None | str | Unset = UNSET
    network: None | str | Unset = UNSET
    chain_id: int | None | Unset = UNSET
    block_number: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    expires_at: None | str | Unset = UNSET
    gas_limit: None | str | Unset = UNSET
    max_fee_per_gas: None | str | Unset = UNSET
    max_priority_fee_per_gas: None | str | Unset = UNSET
    base_fee: None | str | Unset = UNSET
    execution_fee_cap: None | str | Unset = UNSET
    execution_fee_estimate: None | str | Unset = UNSET
    l_1_data_fee_estimate: None | str | Unset = UNSET
    l_1_data_fee_upper_bound: None | str | Unset = UNSET
    l_1_data_fee_reserve: None | str | Unset = UNSET
    total_reserve: None | str | Unset = UNSET
    total_estimate: None | str | Unset = UNSET
    candidate_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quote_id: None | str | Unset
        if isinstance(self.quote_id, Unset):
            quote_id = UNSET
        else:
            quote_id = self.quote_id

        network: None | str | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        else:
            network = self.network

        chain_id: int | None | Unset
        if isinstance(self.chain_id, Unset):
            chain_id = UNSET
        else:
            chain_id = self.chain_id

        block_number: int | None | Unset
        if isinstance(self.block_number, Unset):
            block_number = UNSET
        else:
            block_number = self.block_number

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        gas_limit: None | str | Unset
        if isinstance(self.gas_limit, Unset):
            gas_limit = UNSET
        else:
            gas_limit = self.gas_limit

        max_fee_per_gas: None | str | Unset
        if isinstance(self.max_fee_per_gas, Unset):
            max_fee_per_gas = UNSET
        else:
            max_fee_per_gas = self.max_fee_per_gas

        max_priority_fee_per_gas: None | str | Unset
        if isinstance(self.max_priority_fee_per_gas, Unset):
            max_priority_fee_per_gas = UNSET
        else:
            max_priority_fee_per_gas = self.max_priority_fee_per_gas

        base_fee: None | str | Unset
        if isinstance(self.base_fee, Unset):
            base_fee = UNSET
        else:
            base_fee = self.base_fee

        execution_fee_cap: None | str | Unset
        if isinstance(self.execution_fee_cap, Unset):
            execution_fee_cap = UNSET
        else:
            execution_fee_cap = self.execution_fee_cap

        execution_fee_estimate: None | str | Unset
        if isinstance(self.execution_fee_estimate, Unset):
            execution_fee_estimate = UNSET
        else:
            execution_fee_estimate = self.execution_fee_estimate

        l_1_data_fee_estimate: None | str | Unset
        if isinstance(self.l_1_data_fee_estimate, Unset):
            l_1_data_fee_estimate = UNSET
        else:
            l_1_data_fee_estimate = self.l_1_data_fee_estimate

        l_1_data_fee_upper_bound: None | str | Unset
        if isinstance(self.l_1_data_fee_upper_bound, Unset):
            l_1_data_fee_upper_bound = UNSET
        else:
            l_1_data_fee_upper_bound = self.l_1_data_fee_upper_bound

        l_1_data_fee_reserve: None | str | Unset
        if isinstance(self.l_1_data_fee_reserve, Unset):
            l_1_data_fee_reserve = UNSET
        else:
            l_1_data_fee_reserve = self.l_1_data_fee_reserve

        total_reserve: None | str | Unset
        if isinstance(self.total_reserve, Unset):
            total_reserve = UNSET
        else:
            total_reserve = self.total_reserve

        total_estimate: None | str | Unset
        if isinstance(self.total_estimate, Unset):
            total_estimate = UNSET
        else:
            total_estimate = self.total_estimate

        candidate_hash: None | str | Unset
        if isinstance(self.candidate_hash, Unset):
            candidate_hash = UNSET
        else:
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

        def _parse_quote_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quote_id = _parse_quote_id(d.pop("quoteId", UNSET))

        def _parse_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

        def _parse_chain_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        chain_id = _parse_chain_id(d.pop("chainId", UNSET))

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("blockNumber", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        def _parse_gas_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gas_limit = _parse_gas_limit(d.pop("gasLimit", UNSET))

        def _parse_max_fee_per_gas(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_fee_per_gas = _parse_max_fee_per_gas(d.pop("maxFeePerGas", UNSET))

        def _parse_max_priority_fee_per_gas(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_priority_fee_per_gas = _parse_max_priority_fee_per_gas(d.pop("maxPriorityFeePerGas", UNSET))

        def _parse_base_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_fee = _parse_base_fee(d.pop("baseFee", UNSET))

        def _parse_execution_fee_cap(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        execution_fee_cap = _parse_execution_fee_cap(d.pop("executionFeeCap", UNSET))

        def _parse_execution_fee_estimate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        execution_fee_estimate = _parse_execution_fee_estimate(d.pop("executionFeeEstimate", UNSET))

        def _parse_l_1_data_fee_estimate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        l_1_data_fee_estimate = _parse_l_1_data_fee_estimate(d.pop("l1DataFeeEstimate", UNSET))

        def _parse_l_1_data_fee_upper_bound(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        l_1_data_fee_upper_bound = _parse_l_1_data_fee_upper_bound(d.pop("l1DataFeeUpperBound", UNSET))

        def _parse_l_1_data_fee_reserve(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        l_1_data_fee_reserve = _parse_l_1_data_fee_reserve(d.pop("l1DataFeeReserve", UNSET))

        def _parse_total_reserve(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_reserve = _parse_total_reserve(d.pop("totalReserve", UNSET))

        def _parse_total_estimate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_estimate = _parse_total_estimate(d.pop("totalEstimate", UNSET))

        def _parse_candidate_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        candidate_hash = _parse_candidate_hash(d.pop("candidateHash", UNSET))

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
