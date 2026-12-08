from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_wallet_status_backfill import MarketDataWalletStatusBackfill
from ..models.market_data_wallet_status_size_class import MarketDataWalletStatusSizeClass
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_features import MarketDataFeatures
    from ..models.market_data_indexed_utxos import MarketDataIndexedUtxos


T = TypeVar("T", bound="MarketDataWalletStatus")


@_attrs_define
class MarketDataWalletStatus:
    """What the wallet endpoints serve for this wallet right now. Cheap; never starts a history fetch.

    Attributes:
        stake_address (None | str | Unset):
        size_class (MarketDataWalletStatusSizeClass | Unset): STANDARD: every wallet endpoint serves it. LARGE: the
            wallet holds more indexed UTxOs than history and P&L are computed for.
        indexed_utxos (MarketDataIndexedUtxos | None | Unset):
        backfill (MarketDataWalletStatusBackfill | Unset): Where the wallet's history from before the indexer's start
            stands. NOT_STARTED: the first trades, history or P&L call starts fetching it. DISABLED: never fetched in this
            deployment.
        features (MarketDataFeatures | None | Unset):
        message (None | str | Unset): A sentence a client can show as is.
    """

    stake_address: None | str | Unset = UNSET
    size_class: MarketDataWalletStatusSizeClass | Unset = UNSET
    indexed_utxos: MarketDataIndexedUtxos | None | Unset = UNSET
    backfill: MarketDataWalletStatusBackfill | Unset = UNSET
    features: MarketDataFeatures | None | Unset = UNSET
    message: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_features import MarketDataFeatures
        from ..models.market_data_indexed_utxos import MarketDataIndexedUtxos

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        size_class: str | Unset = UNSET
        if not isinstance(self.size_class, Unset):
            size_class = self.size_class.value

        indexed_utxos: dict[str, Any] | None | Unset
        if isinstance(self.indexed_utxos, Unset):
            indexed_utxos = UNSET
        elif isinstance(self.indexed_utxos, MarketDataIndexedUtxos):
            indexed_utxos = self.indexed_utxos.to_dict()
        else:
            indexed_utxos = self.indexed_utxos

        backfill: str | Unset = UNSET
        if not isinstance(self.backfill, Unset):
            backfill = self.backfill.value

        features: dict[str, Any] | None | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        elif isinstance(self.features, MarketDataFeatures):
            features = self.features.to_dict()
        else:
            features = self.features

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if size_class is not UNSET:
            field_dict["sizeClass"] = size_class
        if indexed_utxos is not UNSET:
            field_dict["indexedUtxos"] = indexed_utxos
        if backfill is not UNSET:
            field_dict["backfill"] = backfill
        if features is not UNSET:
            field_dict["features"] = features
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_features import MarketDataFeatures
        from ..models.market_data_indexed_utxos import MarketDataIndexedUtxos

        d = dict(src_dict)

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        _size_class = d.pop("sizeClass", UNSET)
        size_class: MarketDataWalletStatusSizeClass | Unset
        if isinstance(_size_class, Unset):
            size_class = UNSET
        else:
            size_class = MarketDataWalletStatusSizeClass(_size_class)

        def _parse_indexed_utxos(data: object) -> MarketDataIndexedUtxos | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                indexed_utxos_type_0 = MarketDataIndexedUtxos.from_dict(data)

                return indexed_utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataIndexedUtxos | None | Unset, data)

        indexed_utxos = _parse_indexed_utxos(d.pop("indexedUtxos", UNSET))

        _backfill = d.pop("backfill", UNSET)
        backfill: MarketDataWalletStatusBackfill | Unset
        if isinstance(_backfill, Unset):
            backfill = UNSET
        else:
            backfill = MarketDataWalletStatusBackfill(_backfill)

        def _parse_features(data: object) -> MarketDataFeatures | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                features_type_0 = MarketDataFeatures.from_dict(data)

                return features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataFeatures | None | Unset, data)

        features = _parse_features(d.pop("features", UNSET))

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        market_data_wallet_status = cls(
            stake_address=stake_address,
            size_class=size_class,
            indexed_utxos=indexed_utxos,
            backfill=backfill,
            features=features,
            message=message,
        )

        market_data_wallet_status.additional_properties = d
        return market_data_wallet_status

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
