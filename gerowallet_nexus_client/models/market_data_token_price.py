from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.market_data_token_price_price_source import MarketDataTokenPricePriceSource
from ..models.market_data_token_price_source import MarketDataTokenPriceSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_token_sunset_notice import MarketDataTokenSunsetNotice


T = TypeVar("T", bound="MarketDataTokenPrice")


@_attrs_define
class MarketDataTokenPrice:
    """
    Attributes:
        asset_id (None | str | Unset):
        dex (None | str | Unset):
        asset_name_ascii (None | str | Unset):
        price_ada (float | None | Unset):
        price_usd (float | None | Unset):
        price_eur (float | None | Unset):
        weighted_price_ada (float | None | Unset):
        weighted_price_usd (float | None | Unset):
        quarantined (bool | None | Unset):
        tvl (float | None | Unset):
        volume24h (float | None | Unset):
        organic_volume_24_h (float | None | Unset):
        volume7d (float | None | Unset):
        updated_at (datetime.datetime | None | Unset):
        first_seen (datetime.datetime | None | Unset):
        source (MarketDataTokenPriceSource | Unset): Provenance badge. Absent for on-chain pricing of a registered or
            curated token. SNEKFUN / SOLADA: an off-chain launchpad bonding-curve quote (served only by /market/snekfun and
            /market/solada). SNEKFUN_GRADUATE / SOLADA_GRADUATE: a graduated launchpad token, priced on chain and not in the
            token registry (verified is always false). CHAIN is listed for completeness: the field is omitted rather than
            set to it.
        price_source (MarketDataTokenPricePriceSource | Unset):
        name (None | str | Unset):
        ticker (None | str | Unset):
        price_change_1_h (float | None | Unset):
        price_change_24_h (float | None | Unset):
        price_change_7_d (float | None | Unset):
        price_change_30_d (float | None | Unset):
        price_change_1_h_usd (float | None | Unset):
        price_change_24_h_usd (float | None | Unset):
        price_change_7_d_usd (float | None | Unset):
        price_change_30_d_usd (float | None | Unset):
        price_change_1_h_eur (float | None | Unset):
        price_change_24_h_eur (float | None | Unset):
        price_change_7_d_eur (float | None | Unset):
        price_change_30_d_eur (float | None | Unset):
        market_cap (float | None | Unset):
        market_cap_basis (None | str | Unset):
        fdv (float | None | Unset):
        volume_24_h_ada (float | None | Unset):
        volume_7_d_ada (float | None | Unset):
        market_cap_ada (float | None | Unset):
        fdv_ada (float | None | Unset):
        total_supply (float | None | Unset):
        circulating_supply (float | None | Unset):
        liquidity (float | None | Unset):
        decimals (int | None | Unset):
        fingerprint (None | str | Unset):
        verified (bool | None | Unset):
        is_new (bool | None | Unset):
        holders (int | None | Unset):
        policy_locked (bool | None | Unset): Whether more of this token can still be minted. true = proven locked: a
            native minting script that can no longer be satisfied (every path is cut by a time lock already reached), or a
            Plutus policy hand-verified as one-shot. false = proven open: a native script with a path that can still be
            satisfied now. Absent = unknown (an unverified Plutus policy, or a script that could not be fetched or
            evaluated). Unknown is not a sign of either.
        txn_count_24_h (int | None | Unset):
        maker_count_24_h (int | None | Unset):
        label (None | str | Unset):
        sunset (MarketDataTokenSunsetNotice | None | Unset):
        logo (None | str | Unset):
    """

    asset_id: None | str | Unset = UNSET
    dex: None | str | Unset = UNSET
    asset_name_ascii: None | str | Unset = UNSET
    price_ada: float | None | Unset = UNSET
    price_usd: float | None | Unset = UNSET
    price_eur: float | None | Unset = UNSET
    weighted_price_ada: float | None | Unset = UNSET
    weighted_price_usd: float | None | Unset = UNSET
    quarantined: bool | None | Unset = UNSET
    tvl: float | None | Unset = UNSET
    volume24h: float | None | Unset = UNSET
    organic_volume_24_h: float | None | Unset = UNSET
    volume7d: float | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    first_seen: datetime.datetime | None | Unset = UNSET
    source: MarketDataTokenPriceSource | Unset = UNSET
    price_source: MarketDataTokenPricePriceSource | Unset = UNSET
    name: None | str | Unset = UNSET
    ticker: None | str | Unset = UNSET
    price_change_1_h: float | None | Unset = UNSET
    price_change_24_h: float | None | Unset = UNSET
    price_change_7_d: float | None | Unset = UNSET
    price_change_30_d: float | None | Unset = UNSET
    price_change_1_h_usd: float | None | Unset = UNSET
    price_change_24_h_usd: float | None | Unset = UNSET
    price_change_7_d_usd: float | None | Unset = UNSET
    price_change_30_d_usd: float | None | Unset = UNSET
    price_change_1_h_eur: float | None | Unset = UNSET
    price_change_24_h_eur: float | None | Unset = UNSET
    price_change_7_d_eur: float | None | Unset = UNSET
    price_change_30_d_eur: float | None | Unset = UNSET
    market_cap: float | None | Unset = UNSET
    market_cap_basis: None | str | Unset = UNSET
    fdv: float | None | Unset = UNSET
    volume_24_h_ada: float | None | Unset = UNSET
    volume_7_d_ada: float | None | Unset = UNSET
    market_cap_ada: float | None | Unset = UNSET
    fdv_ada: float | None | Unset = UNSET
    total_supply: float | None | Unset = UNSET
    circulating_supply: float | None | Unset = UNSET
    liquidity: float | None | Unset = UNSET
    decimals: int | None | Unset = UNSET
    fingerprint: None | str | Unset = UNSET
    verified: bool | None | Unset = UNSET
    is_new: bool | None | Unset = UNSET
    holders: int | None | Unset = UNSET
    policy_locked: bool | None | Unset = UNSET
    txn_count_24_h: int | None | Unset = UNSET
    maker_count_24_h: int | None | Unset = UNSET
    label: None | str | Unset = UNSET
    sunset: MarketDataTokenSunsetNotice | None | Unset = UNSET
    logo: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_data_token_sunset_notice import MarketDataTokenSunsetNotice

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        else:
            asset_id = self.asset_id

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        asset_name_ascii: None | str | Unset
        if isinstance(self.asset_name_ascii, Unset):
            asset_name_ascii = UNSET
        else:
            asset_name_ascii = self.asset_name_ascii

        price_ada: float | None | Unset
        if isinstance(self.price_ada, Unset):
            price_ada = UNSET
        else:
            price_ada = self.price_ada

        price_usd: float | None | Unset
        if isinstance(self.price_usd, Unset):
            price_usd = UNSET
        else:
            price_usd = self.price_usd

        price_eur: float | None | Unset
        if isinstance(self.price_eur, Unset):
            price_eur = UNSET
        else:
            price_eur = self.price_eur

        weighted_price_ada: float | None | Unset
        if isinstance(self.weighted_price_ada, Unset):
            weighted_price_ada = UNSET
        else:
            weighted_price_ada = self.weighted_price_ada

        weighted_price_usd: float | None | Unset
        if isinstance(self.weighted_price_usd, Unset):
            weighted_price_usd = UNSET
        else:
            weighted_price_usd = self.weighted_price_usd

        quarantined: bool | None | Unset
        if isinstance(self.quarantined, Unset):
            quarantined = UNSET
        else:
            quarantined = self.quarantined

        tvl: float | None | Unset
        if isinstance(self.tvl, Unset):
            tvl = UNSET
        else:
            tvl = self.tvl

        volume24h: float | None | Unset
        if isinstance(self.volume24h, Unset):
            volume24h = UNSET
        else:
            volume24h = self.volume24h

        organic_volume_24_h: float | None | Unset
        if isinstance(self.organic_volume_24_h, Unset):
            organic_volume_24_h = UNSET
        else:
            organic_volume_24_h = self.organic_volume_24_h

        volume7d: float | None | Unset
        if isinstance(self.volume7d, Unset):
            volume7d = UNSET
        else:
            volume7d = self.volume7d

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        first_seen: None | str | Unset
        if isinstance(self.first_seen, Unset):
            first_seen = UNSET
        elif isinstance(self.first_seen, datetime.datetime):
            first_seen = self.first_seen.isoformat()
        else:
            first_seen = self.first_seen

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        price_source: str | Unset = UNSET
        if not isinstance(self.price_source, Unset):
            price_source = self.price_source.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        ticker: None | str | Unset
        if isinstance(self.ticker, Unset):
            ticker = UNSET
        else:
            ticker = self.ticker

        price_change_1_h: float | None | Unset
        if isinstance(self.price_change_1_h, Unset):
            price_change_1_h = UNSET
        else:
            price_change_1_h = self.price_change_1_h

        price_change_24_h: float | None | Unset
        if isinstance(self.price_change_24_h, Unset):
            price_change_24_h = UNSET
        else:
            price_change_24_h = self.price_change_24_h

        price_change_7_d: float | None | Unset
        if isinstance(self.price_change_7_d, Unset):
            price_change_7_d = UNSET
        else:
            price_change_7_d = self.price_change_7_d

        price_change_30_d: float | None | Unset
        if isinstance(self.price_change_30_d, Unset):
            price_change_30_d = UNSET
        else:
            price_change_30_d = self.price_change_30_d

        price_change_1_h_usd: float | None | Unset
        if isinstance(self.price_change_1_h_usd, Unset):
            price_change_1_h_usd = UNSET
        else:
            price_change_1_h_usd = self.price_change_1_h_usd

        price_change_24_h_usd: float | None | Unset
        if isinstance(self.price_change_24_h_usd, Unset):
            price_change_24_h_usd = UNSET
        else:
            price_change_24_h_usd = self.price_change_24_h_usd

        price_change_7_d_usd: float | None | Unset
        if isinstance(self.price_change_7_d_usd, Unset):
            price_change_7_d_usd = UNSET
        else:
            price_change_7_d_usd = self.price_change_7_d_usd

        price_change_30_d_usd: float | None | Unset
        if isinstance(self.price_change_30_d_usd, Unset):
            price_change_30_d_usd = UNSET
        else:
            price_change_30_d_usd = self.price_change_30_d_usd

        price_change_1_h_eur: float | None | Unset
        if isinstance(self.price_change_1_h_eur, Unset):
            price_change_1_h_eur = UNSET
        else:
            price_change_1_h_eur = self.price_change_1_h_eur

        price_change_24_h_eur: float | None | Unset
        if isinstance(self.price_change_24_h_eur, Unset):
            price_change_24_h_eur = UNSET
        else:
            price_change_24_h_eur = self.price_change_24_h_eur

        price_change_7_d_eur: float | None | Unset
        if isinstance(self.price_change_7_d_eur, Unset):
            price_change_7_d_eur = UNSET
        else:
            price_change_7_d_eur = self.price_change_7_d_eur

        price_change_30_d_eur: float | None | Unset
        if isinstance(self.price_change_30_d_eur, Unset):
            price_change_30_d_eur = UNSET
        else:
            price_change_30_d_eur = self.price_change_30_d_eur

        market_cap: float | None | Unset
        if isinstance(self.market_cap, Unset):
            market_cap = UNSET
        else:
            market_cap = self.market_cap

        market_cap_basis: None | str | Unset
        if isinstance(self.market_cap_basis, Unset):
            market_cap_basis = UNSET
        else:
            market_cap_basis = self.market_cap_basis

        fdv: float | None | Unset
        if isinstance(self.fdv, Unset):
            fdv = UNSET
        else:
            fdv = self.fdv

        volume_24_h_ada: float | None | Unset
        if isinstance(self.volume_24_h_ada, Unset):
            volume_24_h_ada = UNSET
        else:
            volume_24_h_ada = self.volume_24_h_ada

        volume_7_d_ada: float | None | Unset
        if isinstance(self.volume_7_d_ada, Unset):
            volume_7_d_ada = UNSET
        else:
            volume_7_d_ada = self.volume_7_d_ada

        market_cap_ada: float | None | Unset
        if isinstance(self.market_cap_ada, Unset):
            market_cap_ada = UNSET
        else:
            market_cap_ada = self.market_cap_ada

        fdv_ada: float | None | Unset
        if isinstance(self.fdv_ada, Unset):
            fdv_ada = UNSET
        else:
            fdv_ada = self.fdv_ada

        total_supply: float | None | Unset
        if isinstance(self.total_supply, Unset):
            total_supply = UNSET
        else:
            total_supply = self.total_supply

        circulating_supply: float | None | Unset
        if isinstance(self.circulating_supply, Unset):
            circulating_supply = UNSET
        else:
            circulating_supply = self.circulating_supply

        liquidity: float | None | Unset
        if isinstance(self.liquidity, Unset):
            liquidity = UNSET
        else:
            liquidity = self.liquidity

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        fingerprint: None | str | Unset
        if isinstance(self.fingerprint, Unset):
            fingerprint = UNSET
        else:
            fingerprint = self.fingerprint

        verified: bool | None | Unset
        if isinstance(self.verified, Unset):
            verified = UNSET
        else:
            verified = self.verified

        is_new: bool | None | Unset
        if isinstance(self.is_new, Unset):
            is_new = UNSET
        else:
            is_new = self.is_new

        holders: int | None | Unset
        if isinstance(self.holders, Unset):
            holders = UNSET
        else:
            holders = self.holders

        policy_locked: bool | None | Unset
        if isinstance(self.policy_locked, Unset):
            policy_locked = UNSET
        else:
            policy_locked = self.policy_locked

        txn_count_24_h: int | None | Unset
        if isinstance(self.txn_count_24_h, Unset):
            txn_count_24_h = UNSET
        else:
            txn_count_24_h = self.txn_count_24_h

        maker_count_24_h: int | None | Unset
        if isinstance(self.maker_count_24_h, Unset):
            maker_count_24_h = UNSET
        else:
            maker_count_24_h = self.maker_count_24_h

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        sunset: dict[str, Any] | None | Unset
        if isinstance(self.sunset, Unset):
            sunset = UNSET
        elif isinstance(self.sunset, MarketDataTokenSunsetNotice):
            sunset = self.sunset.to_dict()
        else:
            sunset = self.sunset

        logo: None | str | Unset
        if isinstance(self.logo, Unset):
            logo = UNSET
        else:
            logo = self.logo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if dex is not UNSET:
            field_dict["dex"] = dex
        if asset_name_ascii is not UNSET:
            field_dict["assetNameAscii"] = asset_name_ascii
        if price_ada is not UNSET:
            field_dict["priceAda"] = price_ada
        if price_usd is not UNSET:
            field_dict["priceUsd"] = price_usd
        if price_eur is not UNSET:
            field_dict["priceEur"] = price_eur
        if weighted_price_ada is not UNSET:
            field_dict["weightedPriceAda"] = weighted_price_ada
        if weighted_price_usd is not UNSET:
            field_dict["weightedPriceUsd"] = weighted_price_usd
        if quarantined is not UNSET:
            field_dict["quarantined"] = quarantined
        if tvl is not UNSET:
            field_dict["tvl"] = tvl
        if volume24h is not UNSET:
            field_dict["volume24h"] = volume24h
        if organic_volume_24_h is not UNSET:
            field_dict["organicVolume24h"] = organic_volume_24_h
        if volume7d is not UNSET:
            field_dict["volume7d"] = volume7d
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if source is not UNSET:
            field_dict["source"] = source
        if price_source is not UNSET:
            field_dict["priceSource"] = price_source
        if name is not UNSET:
            field_dict["name"] = name
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if price_change_1_h is not UNSET:
            field_dict["priceChange1h"] = price_change_1_h
        if price_change_24_h is not UNSET:
            field_dict["priceChange24h"] = price_change_24_h
        if price_change_7_d is not UNSET:
            field_dict["priceChange7d"] = price_change_7_d
        if price_change_30_d is not UNSET:
            field_dict["priceChange30d"] = price_change_30_d
        if price_change_1_h_usd is not UNSET:
            field_dict["priceChange1hUsd"] = price_change_1_h_usd
        if price_change_24_h_usd is not UNSET:
            field_dict["priceChange24hUsd"] = price_change_24_h_usd
        if price_change_7_d_usd is not UNSET:
            field_dict["priceChange7dUsd"] = price_change_7_d_usd
        if price_change_30_d_usd is not UNSET:
            field_dict["priceChange30dUsd"] = price_change_30_d_usd
        if price_change_1_h_eur is not UNSET:
            field_dict["priceChange1hEur"] = price_change_1_h_eur
        if price_change_24_h_eur is not UNSET:
            field_dict["priceChange24hEur"] = price_change_24_h_eur
        if price_change_7_d_eur is not UNSET:
            field_dict["priceChange7dEur"] = price_change_7_d_eur
        if price_change_30_d_eur is not UNSET:
            field_dict["priceChange30dEur"] = price_change_30_d_eur
        if market_cap is not UNSET:
            field_dict["marketCap"] = market_cap
        if market_cap_basis is not UNSET:
            field_dict["marketCapBasis"] = market_cap_basis
        if fdv is not UNSET:
            field_dict["fdv"] = fdv
        if volume_24_h_ada is not UNSET:
            field_dict["volume24hAda"] = volume_24_h_ada
        if volume_7_d_ada is not UNSET:
            field_dict["volume7dAda"] = volume_7_d_ada
        if market_cap_ada is not UNSET:
            field_dict["marketCapAda"] = market_cap_ada
        if fdv_ada is not UNSET:
            field_dict["fdvAda"] = fdv_ada
        if total_supply is not UNSET:
            field_dict["totalSupply"] = total_supply
        if circulating_supply is not UNSET:
            field_dict["circulatingSupply"] = circulating_supply
        if liquidity is not UNSET:
            field_dict["liquidity"] = liquidity
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if verified is not UNSET:
            field_dict["verified"] = verified
        if is_new is not UNSET:
            field_dict["isNew"] = is_new
        if holders is not UNSET:
            field_dict["holders"] = holders
        if policy_locked is not UNSET:
            field_dict["policyLocked"] = policy_locked
        if txn_count_24_h is not UNSET:
            field_dict["txnCount24h"] = txn_count_24_h
        if maker_count_24_h is not UNSET:
            field_dict["makerCount24h"] = maker_count_24_h
        if label is not UNSET:
            field_dict["label"] = label
        if sunset is not UNSET:
            field_dict["sunset"] = sunset
        if logo is not UNSET:
            field_dict["logo"] = logo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_token_sunset_notice import MarketDataTokenSunsetNotice

        d = dict(src_dict)

        def _parse_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_id = _parse_asset_id(d.pop("assetId", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_asset_name_ascii(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_name_ascii = _parse_asset_name_ascii(d.pop("assetNameAscii", UNSET))

        def _parse_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_ada = _parse_price_ada(d.pop("priceAda", UNSET))

        def _parse_price_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_usd = _parse_price_usd(d.pop("priceUsd", UNSET))

        def _parse_price_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_eur = _parse_price_eur(d.pop("priceEur", UNSET))

        def _parse_weighted_price_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weighted_price_ada = _parse_weighted_price_ada(d.pop("weightedPriceAda", UNSET))

        def _parse_weighted_price_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weighted_price_usd = _parse_weighted_price_usd(d.pop("weightedPriceUsd", UNSET))

        def _parse_quarantined(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        quarantined = _parse_quarantined(d.pop("quarantined", UNSET))

        def _parse_tvl(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tvl = _parse_tvl(d.pop("tvl", UNSET))

        def _parse_volume24h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume24h = _parse_volume24h(d.pop("volume24h", UNSET))

        def _parse_organic_volume_24_h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        organic_volume_24_h = _parse_organic_volume_24_h(d.pop("organicVolume24h", UNSET))

        def _parse_volume7d(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume7d = _parse_volume7d(d.pop("volume7d", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        def _parse_first_seen(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_seen_type_0 = datetime.datetime.fromisoformat(data)

                return first_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_seen = _parse_first_seen(d.pop("firstSeen", UNSET))

        _source = d.pop("source", UNSET)
        source: MarketDataTokenPriceSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = MarketDataTokenPriceSource(_source)

        _price_source = d.pop("priceSource", UNSET)
        price_source: MarketDataTokenPricePriceSource | Unset
        if isinstance(_price_source, Unset):
            price_source = UNSET
        else:
            price_source = MarketDataTokenPricePriceSource(_price_source)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticker = _parse_ticker(d.pop("ticker", UNSET))

        def _parse_price_change_1_h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_1_h = _parse_price_change_1_h(d.pop("priceChange1h", UNSET))

        def _parse_price_change_24_h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_24_h = _parse_price_change_24_h(d.pop("priceChange24h", UNSET))

        def _parse_price_change_7_d(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_7_d = _parse_price_change_7_d(d.pop("priceChange7d", UNSET))

        def _parse_price_change_30_d(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_30_d = _parse_price_change_30_d(d.pop("priceChange30d", UNSET))

        def _parse_price_change_1_h_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_1_h_usd = _parse_price_change_1_h_usd(d.pop("priceChange1hUsd", UNSET))

        def _parse_price_change_24_h_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_24_h_usd = _parse_price_change_24_h_usd(d.pop("priceChange24hUsd", UNSET))

        def _parse_price_change_7_d_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_7_d_usd = _parse_price_change_7_d_usd(d.pop("priceChange7dUsd", UNSET))

        def _parse_price_change_30_d_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_30_d_usd = _parse_price_change_30_d_usd(d.pop("priceChange30dUsd", UNSET))

        def _parse_price_change_1_h_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_1_h_eur = _parse_price_change_1_h_eur(d.pop("priceChange1hEur", UNSET))

        def _parse_price_change_24_h_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_24_h_eur = _parse_price_change_24_h_eur(d.pop("priceChange24hEur", UNSET))

        def _parse_price_change_7_d_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_7_d_eur = _parse_price_change_7_d_eur(d.pop("priceChange7dEur", UNSET))

        def _parse_price_change_30_d_eur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_change_30_d_eur = _parse_price_change_30_d_eur(d.pop("priceChange30dEur", UNSET))

        def _parse_market_cap(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        market_cap = _parse_market_cap(d.pop("marketCap", UNSET))

        def _parse_market_cap_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        market_cap_basis = _parse_market_cap_basis(d.pop("marketCapBasis", UNSET))

        def _parse_fdv(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fdv = _parse_fdv(d.pop("fdv", UNSET))

        def _parse_volume_24_h_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_24_h_ada = _parse_volume_24_h_ada(d.pop("volume24hAda", UNSET))

        def _parse_volume_7_d_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_7_d_ada = _parse_volume_7_d_ada(d.pop("volume7dAda", UNSET))

        def _parse_market_cap_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        market_cap_ada = _parse_market_cap_ada(d.pop("marketCapAda", UNSET))

        def _parse_fdv_ada(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fdv_ada = _parse_fdv_ada(d.pop("fdvAda", UNSET))

        def _parse_total_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_supply = _parse_total_supply(d.pop("totalSupply", UNSET))

        def _parse_circulating_supply(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        circulating_supply = _parse_circulating_supply(d.pop("circulatingSupply", UNSET))

        def _parse_liquidity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        liquidity = _parse_liquidity(d.pop("liquidity", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        def _parse_fingerprint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fingerprint = _parse_fingerprint(d.pop("fingerprint", UNSET))

        def _parse_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verified = _parse_verified(d.pop("verified", UNSET))

        def _parse_is_new(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_new = _parse_is_new(d.pop("isNew", UNSET))

        def _parse_holders(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        holders = _parse_holders(d.pop("holders", UNSET))

        def _parse_policy_locked(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        policy_locked = _parse_policy_locked(d.pop("policyLocked", UNSET))

        def _parse_txn_count_24_h(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        txn_count_24_h = _parse_txn_count_24_h(d.pop("txnCount24h", UNSET))

        def _parse_maker_count_24_h(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        maker_count_24_h = _parse_maker_count_24_h(d.pop("makerCount24h", UNSET))

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_sunset(data: object) -> MarketDataTokenSunsetNotice | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sunset_type_0 = MarketDataTokenSunsetNotice.from_dict(data)

                return sunset_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketDataTokenSunsetNotice | None | Unset, data)

        sunset = _parse_sunset(d.pop("sunset", UNSET))

        def _parse_logo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo = _parse_logo(d.pop("logo", UNSET))

        market_data_token_price = cls(
            asset_id=asset_id,
            dex=dex,
            asset_name_ascii=asset_name_ascii,
            price_ada=price_ada,
            price_usd=price_usd,
            price_eur=price_eur,
            weighted_price_ada=weighted_price_ada,
            weighted_price_usd=weighted_price_usd,
            quarantined=quarantined,
            tvl=tvl,
            volume24h=volume24h,
            organic_volume_24_h=organic_volume_24_h,
            volume7d=volume7d,
            updated_at=updated_at,
            first_seen=first_seen,
            source=source,
            price_source=price_source,
            name=name,
            ticker=ticker,
            price_change_1_h=price_change_1_h,
            price_change_24_h=price_change_24_h,
            price_change_7_d=price_change_7_d,
            price_change_30_d=price_change_30_d,
            price_change_1_h_usd=price_change_1_h_usd,
            price_change_24_h_usd=price_change_24_h_usd,
            price_change_7_d_usd=price_change_7_d_usd,
            price_change_30_d_usd=price_change_30_d_usd,
            price_change_1_h_eur=price_change_1_h_eur,
            price_change_24_h_eur=price_change_24_h_eur,
            price_change_7_d_eur=price_change_7_d_eur,
            price_change_30_d_eur=price_change_30_d_eur,
            market_cap=market_cap,
            market_cap_basis=market_cap_basis,
            fdv=fdv,
            volume_24_h_ada=volume_24_h_ada,
            volume_7_d_ada=volume_7_d_ada,
            market_cap_ada=market_cap_ada,
            fdv_ada=fdv_ada,
            total_supply=total_supply,
            circulating_supply=circulating_supply,
            liquidity=liquidity,
            decimals=decimals,
            fingerprint=fingerprint,
            verified=verified,
            is_new=is_new,
            holders=holders,
            policy_locked=policy_locked,
            txn_count_24_h=txn_count_24_h,
            maker_count_24_h=maker_count_24_h,
            label=label,
            sunset=sunset,
            logo=logo,
        )

        market_data_token_price.additional_properties = d
        return market_data_token_price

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
