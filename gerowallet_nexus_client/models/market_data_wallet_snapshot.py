from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataWalletSnapshot")


@_attrs_define
class MarketDataWalletSnapshot:
    """
    Attributes:
        timestamp (int | None | Unset):
        total_value_ada (float | None | Unset):
        total_value_usd (float | None | Unset):
        total_value_eur (float | None | Unset):
        ada_balance (float | None | Unset):
        token_value_ada (float | None | Unset):
        nft_value_ada (float | None | Unset):
    """

    timestamp: int | None | Unset = UNSET
    total_value_ada: float | None | Unset = UNSET
    total_value_usd: float | None | Unset = UNSET
    total_value_eur: float | None | Unset = UNSET
    ada_balance: float | None | Unset = UNSET
    token_value_ada: float | None | Unset = UNSET
    nft_value_ada: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        timestamp: int | None | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        total_value_ada: float | None | Unset
        if isinstance(self.total_value_ada, Unset):
            total_value_ada = UNSET
        else:
            total_value_ada = self.total_value_ada

        total_value_usd: float | None | Unset
        if isinstance(self.total_value_usd, Unset):
            total_value_usd = UNSET
        else:
            total_value_usd = self.total_value_usd

        total_value_eur: float | None | Unset
        if isinstance(self.total_value_eur, Unset):
            total_value_eur = UNSET
        else:
            total_value_eur = self.total_value_eur

        ada_balance: float | None | Unset
        if isinstance(self.ada_balance, Unset):
            ada_balance = UNSET
        else:
            ada_balance = self.ada_balance

        token_value_ada: float | None | Unset
        if isinstance(self.token_value_ada, Unset):
            token_value_ada = UNSET
        else:
            token_value_ada = self.token_value_ada

        nft_value_ada: float | None | Unset
        if isinstance(self.nft_value_ada, Unset):
            nft_value_ada = UNSET
        else:
            nft_value_ada = self.nft_value_ada

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if total_value_ada is not UNSET:
            field_dict["totalValueAda"] = total_value_ada
        if total_value_usd is not UNSET:
            field_dict["totalValueUsd"] = total_value_usd
        if total_value_eur is not UNSET:
            field_dict["totalValueEur"] = total_value_eur
        if ada_balance is not UNSET:
            field_dict["adaBalance"] = ada_balance
        if token_value_ada is not UNSET:
            field_dict["tokenValueAda"] = token_value_ada
        if nft_value_ada is not UNSET:
            field_dict["nftValueAda"] = nft_value_ada

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_total_value_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_value_ada = _parse_total_value_ada(d.pop("totalValueAda", UNSET))

        def _parse_total_value_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_value_usd = _parse_total_value_usd(d.pop("totalValueUsd", UNSET))

        def _parse_total_value_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_value_eur = _parse_total_value_eur(d.pop("totalValueEur", UNSET))

        def _parse_ada_balance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ada_balance = _parse_ada_balance(d.pop("adaBalance", UNSET))

        def _parse_token_value_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        token_value_ada = _parse_token_value_ada(d.pop("tokenValueAda", UNSET))

        def _parse_nft_value_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        nft_value_ada = _parse_nft_value_ada(d.pop("nftValueAda", UNSET))

        market_data_wallet_snapshot = cls(
            timestamp=timestamp,
            total_value_ada=total_value_ada,
            total_value_usd=total_value_usd,
            total_value_eur=total_value_eur,
            ada_balance=ada_balance,
            token_value_ada=token_value_ada,
            nft_value_ada=nft_value_ada,
        )

        market_data_wallet_snapshot.additional_properties = d
        return market_data_wallet_snapshot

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
