from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
            status (None | str | Unset): Always PENDING. Example: PENDING.
            reason (None | str | Unset): Why the answer is not ready. BACKFILL: the wallet's history from before the
                indexer's start is being fetched. Other reasons may be added; treat an unknown one as BACKFILL. Example:
                BACKFILL.
            wallets (list[MarketDataWalletBackfillState] | None | Unset): Every requested wallet with the state of its
                history fetch.
            retry_after_seconds (int | None | Unset): Seconds to wait before retrying. Also sent as the Retry-After header.
                Example: 30.
            message (None | str | Unset): Human-readable explanation.
    """

    status: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    wallets: list[MarketDataWalletBackfillState] | None | Unset = UNSET
    retry_after_seconds: int | None | Unset = UNSET
    message: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        wallets: list[dict[str, Any]] | None | Unset
        if isinstance(self.wallets, Unset):
            wallets = UNSET
        elif isinstance(self.wallets, list):
            wallets = []
            for wallets_type_0_item_data in self.wallets:
                wallets_type_0_item = wallets_type_0_item_data.to_dict()
                wallets.append(wallets_type_0_item)

        else:
            wallets = self.wallets

        retry_after_seconds: int | None | Unset
        if isinstance(self.retry_after_seconds, Unset):
            retry_after_seconds = UNSET
        else:
            retry_after_seconds = self.retry_after_seconds

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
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

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_wallets(data: object) -> list[MarketDataWalletBackfillState] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                wallets_type_0 = []
                _wallets_type_0 = data
                for wallets_type_0_item_data in _wallets_type_0:
                    wallets_type_0_item = MarketDataWalletBackfillState.from_dict(wallets_type_0_item_data)

                    wallets_type_0.append(wallets_type_0_item)

                return wallets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MarketDataWalletBackfillState] | None | Unset, data)

        wallets = _parse_wallets(d.pop("wallets", UNSET))

        def _parse_retry_after_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retry_after_seconds = _parse_retry_after_seconds(d.pop("retryAfterSeconds", UNSET))

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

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
