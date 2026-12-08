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
        stake_address (str | Unset):
        stake_addresses (list[str] | Unset):
        total_realized_pnl_ada (float | Unset):
        total_unrealized_pnl_ada (float | Unset):
        total_pnl_ada (float | Unset):
        tokens (list[MarketDataWalletPnl] | Unset):
        truncated (bool | Unset):
        total_transactions (int | Unset):
        processed_transactions (int | Unset):
        cost_basis_method (str | Unset):
    """

    stake_address: str | Unset = UNSET
    stake_addresses: list[str] | Unset = UNSET
    total_realized_pnl_ada: float | Unset = UNSET
    total_unrealized_pnl_ada: float | Unset = UNSET
    total_pnl_ada: float | Unset = UNSET
    tokens: list[MarketDataWalletPnl] | Unset = UNSET
    truncated: bool | Unset = UNSET
    total_transactions: int | Unset = UNSET
    processed_transactions: int | Unset = UNSET
    cost_basis_method: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        stake_addresses: list[str] | Unset = UNSET
        if not isinstance(self.stake_addresses, Unset):
            stake_addresses = self.stake_addresses

        total_realized_pnl_ada = self.total_realized_pnl_ada

        total_unrealized_pnl_ada = self.total_unrealized_pnl_ada

        total_pnl_ada = self.total_pnl_ada

        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)

        truncated = self.truncated

        total_transactions = self.total_transactions

        processed_transactions = self.processed_transactions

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
        stake_address = d.pop("stakeAddress", UNSET)

        stake_addresses = cast(list[str], d.pop("stakeAddresses", UNSET))

        total_realized_pnl_ada = d.pop("totalRealizedPnlAda", UNSET)

        total_unrealized_pnl_ada = d.pop("totalUnrealizedPnlAda", UNSET)

        total_pnl_ada = d.pop("totalPnlAda", UNSET)

        _tokens = d.pop("tokens", UNSET)
        tokens: list[MarketDataWalletPnl] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = MarketDataWalletPnl.from_dict(tokens_item_data)

                tokens.append(tokens_item)

        truncated = d.pop("truncated", UNSET)

        total_transactions = d.pop("totalTransactions", UNSET)

        processed_transactions = d.pop("processedTransactions", UNSET)

        cost_basis_method = d.pop("costBasisMethod", UNSET)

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
