from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_wallet_backfill_state import MarketDataWalletBackfillState


T = TypeVar("T", bound="MarketDataWalletBackfillPending")


@_attrs_define
class MarketDataWalletBackfillPending:
    """Wallet history or P&L is not ready: the history of at least one requested wallet from before the indexer's start is
    still being fetched. Retry after retryAfterSeconds; the fetch continues in the background between calls.

        Attributes:
            status (str | Unset): Always PENDING. Example: PENDING.
            reason (str | Unset): Why the answer is not ready. BACKFILL: the wallet's history from before the indexer's
                start is being fetched. Other reasons may be added; treat an unknown one as BACKFILL. Example: BACKFILL.
            wallets (list[MarketDataWalletBackfillState] | Unset): Every requested wallet with the state of its history
                fetch.
            retry_after_seconds (int | Unset): Seconds to wait before retrying. Also sent as the Retry-After header.
                Example: 30.
            message (str | Unset): Human-readable explanation.
    """

    status: str | Unset = UNSET
    reason: str | Unset = UNSET
    wallets: list[MarketDataWalletBackfillState] | Unset = UNSET
    retry_after_seconds: int | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        reason = self.reason

        wallets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.wallets, Unset):
            wallets = []
            for wallets_item_data in self.wallets:
                wallets_item = wallets_item_data.to_dict()
                wallets.append(wallets_item)

        retry_after_seconds = self.retry_after_seconds

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if wallets is not UNSET:
            field_dict["wallets"] = wallets
        if retry_after_seconds is not UNSET:
            field_dict["retryAfterSeconds"] = retry_after_seconds
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_wallet_backfill_state import MarketDataWalletBackfillState

        d = dict(src_dict)
        status = d.pop("status", UNSET)

        reason = d.pop("reason", UNSET)

        _wallets = d.pop("wallets", UNSET)
        wallets: list[MarketDataWalletBackfillState] | Unset = UNSET
        if _wallets is not UNSET:
            wallets = []
            for wallets_item_data in _wallets:
                wallets_item = MarketDataWalletBackfillState.from_dict(wallets_item_data)

                wallets.append(wallets_item)

        retry_after_seconds = d.pop("retryAfterSeconds", UNSET)

        message = d.pop("message", UNSET)

        market_data_wallet_backfill_pending = cls(
            status=status,
            reason=reason,
            wallets=wallets,
            retry_after_seconds=retry_after_seconds,
            message=message,
        )

        market_data_wallet_backfill_pending.additional_properties = d
        return market_data_wallet_backfill_pending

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
