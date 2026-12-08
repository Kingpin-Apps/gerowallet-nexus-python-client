from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_wallet_pnl import MarketDataWalletPnl


T = TypeVar("T", bound="MarketDataWalletPnlSummary")


@_attrs_define
class MarketDataWalletPnlSummary:
    """
    Attributes:
        stake_address (None | str | Unset):
        stake_addresses (list[str] | None | Unset):
        total_realized_pnl_ada (float | None | Unset):
        total_unrealized_pnl_ada (float | None | Unset):
        total_pnl_ada (float | None | Unset):
        tokens (list[MarketDataWalletPnl] | None | Unset):
        truncated (bool | None | Unset):
        total_transactions (int | None | Unset):
        processed_transactions (int | None | Unset):
        cost_basis_method (None | str | Unset):
    """

    stake_address: None | str | Unset = UNSET
    stake_addresses: list[str] | None | Unset = UNSET
    total_realized_pnl_ada: float | None | Unset = UNSET
    total_unrealized_pnl_ada: float | None | Unset = UNSET
    total_pnl_ada: float | None | Unset = UNSET
    tokens: list[MarketDataWalletPnl] | None | Unset = UNSET
    truncated: bool | None | Unset = UNSET
    total_transactions: int | None | Unset = UNSET
    processed_transactions: int | None | Unset = UNSET
    cost_basis_method: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        stake_addresses: list[str] | None | Unset
        if isinstance(self.stake_addresses, Unset):
            stake_addresses = UNSET
        elif isinstance(self.stake_addresses, list):
            stake_addresses = self.stake_addresses

        else:
            stake_addresses = self.stake_addresses

        total_realized_pnl_ada: float | None | Unset
        if isinstance(self.total_realized_pnl_ada, Unset):
            total_realized_pnl_ada = UNSET
        else:
            total_realized_pnl_ada = self.total_realized_pnl_ada

        total_unrealized_pnl_ada: float | None | Unset
        if isinstance(self.total_unrealized_pnl_ada, Unset):
            total_unrealized_pnl_ada = UNSET
        else:
            total_unrealized_pnl_ada = self.total_unrealized_pnl_ada

        total_pnl_ada: float | None | Unset
        if isinstance(self.total_pnl_ada, Unset):
            total_pnl_ada = UNSET
        else:
            total_pnl_ada = self.total_pnl_ada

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

        truncated: bool | None | Unset
        if isinstance(self.truncated, Unset):
            truncated = UNSET
        else:
            truncated = self.truncated

        total_transactions: int | None | Unset
        if isinstance(self.total_transactions, Unset):
            total_transactions = UNSET
        else:
            total_transactions = self.total_transactions

        processed_transactions: int | None | Unset
        if isinstance(self.processed_transactions, Unset):
            processed_transactions = UNSET
        else:
            processed_transactions = self.processed_transactions

        cost_basis_method: None | str | Unset
        if isinstance(self.cost_basis_method, Unset):
            cost_basis_method = UNSET
        else:
            cost_basis_method = self.cost_basis_method

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if stake_addresses is not UNSET:
            field_dict["stakeAddresses"] = stake_addresses
        if total_realized_pnl_ada is not UNSET:
            field_dict["totalRealizedPnlAda"] = total_realized_pnl_ada
        if total_unrealized_pnl_ada is not UNSET:
            field_dict["totalUnrealizedPnlAda"] = total_unrealized_pnl_ada
        if total_pnl_ada is not UNSET:
            field_dict["totalPnlAda"] = total_pnl_ada
        if tokens is not UNSET:
            field_dict["tokens"] = tokens
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if total_transactions is not UNSET:
            field_dict["totalTransactions"] = total_transactions
        if processed_transactions is not UNSET:
            field_dict["processedTransactions"] = processed_transactions
        if cost_basis_method is not UNSET:
            field_dict["costBasisMethod"] = cost_basis_method

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_wallet_pnl import MarketDataWalletPnl

        d = dict(src_dict)

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_stake_addresses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stake_addresses_type_0 = cast(list[str], data)

                return stake_addresses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        stake_addresses = _parse_stake_addresses(d.pop("stakeAddresses", UNSET))

        def _parse_total_realized_pnl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_realized_pnl_ada = _parse_total_realized_pnl_ada(d.pop("totalRealizedPnlAda", UNSET))

        def _parse_total_unrealized_pnl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_unrealized_pnl_ada = _parse_total_unrealized_pnl_ada(d.pop("totalUnrealizedPnlAda", UNSET))

        def _parse_total_pnl_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_pnl_ada = _parse_total_pnl_ada(d.pop("totalPnlAda", UNSET))

        def _parse_tokens(data: object) -> list[MarketDataWalletPnl] | None | Unset:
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
                    tokens_type_0_item = MarketDataWalletPnl.from_dict(tokens_type_0_item_data)

                    tokens_type_0.append(tokens_type_0_item)

                return tokens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataWalletPnl] | None | Unset, data)

        tokens = _parse_tokens(d.pop("tokens", UNSET))

        def _parse_truncated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        truncated = _parse_truncated(d.pop("truncated", UNSET))

        def _parse_total_transactions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_transactions = _parse_total_transactions(d.pop("totalTransactions", UNSET))

        def _parse_processed_transactions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        processed_transactions = _parse_processed_transactions(d.pop("processedTransactions", UNSET))

        def _parse_cost_basis_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_basis_method = _parse_cost_basis_method(d.pop("costBasisMethod", UNSET))

        market_data_wallet_pnl_summary = cls(
            stake_address=stake_address,
            stake_addresses=stake_addresses,
            total_realized_pnl_ada=total_realized_pnl_ada,
            total_unrealized_pnl_ada=total_unrealized_pnl_ada,
            total_pnl_ada=total_pnl_ada,
            tokens=tokens,
            truncated=truncated,
            total_transactions=total_transactions,
            processed_transactions=processed_transactions,
            cost_basis_method=cost_basis_method,
        )

        market_data_wallet_pnl_summary.additional_properties = d
        return market_data_wallet_pnl_summary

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
