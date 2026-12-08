from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        asset_id (str | Unset):
        dex (str | Unset):
        asset_name_ascii (str | Unset):
        price_ada (float | Unset):
        price_usd (float | Unset):
        price_eur (float | Unset):
        weighted_price_ada (float | Unset):
        weighted_price_usd (float | Unset):
        quarantined (bool | Unset):
        tvl (float | Unset):
        volume24h (float | Unset):
        organic_volume_24_h (float | Unset):
        volume7d (float | Unset):
        updated_at (datetime.datetime | Unset):
        first_seen (datetime.datetime | Unset):
        source (MarketDataTokenPriceSource | Unset): Provenance badge. Absent for on-chain pricing of a registered or
            curated token. SNEKFUN / SOLADA: an off-chain launchpad bonding-curve quote (served only by /market/snekfun and
            /market/solada). SNEKFUN_GRADUATE / SOLADA_GRADUATE: a graduated launchpad token, priced on chain and not in the
            token registry (verified is always false). CHAIN is listed for completeness: the field is omitted rather than
            set to it.
        price_source (MarketDataTokenPricePriceSource | Unset):
        name (str | Unset):
        ticker (str | Unset):
        price_change_1_h (float | Unset):
        price_change_24_h (float | Unset):
        price_change_7_d (float | Unset):
        price_change_30_d (float | Unset):
        price_change_1_h_usd (float | Unset):
        price_change_24_h_usd (float | Unset):
        price_change_7_d_usd (float | Unset):
        price_change_30_d_usd (float | Unset):
        price_change_1_h_eur (float | Unset):
        price_change_24_h_eur (float | Unset):
        price_change_7_d_eur (float | Unset):
        price_change_30_d_eur (float | Unset):
        market_cap (float | Unset):
        market_cap_basis (str | Unset):
        fdv (float | Unset):
        volume_24_h_ada (float | Unset):
        volume_7_d_ada (float | Unset):
        market_cap_ada (float | Unset):
        fdv_ada (float | Unset):
        total_supply (float | Unset):
        circulating_supply (float | Unset):
        liquidity (float | Unset):
        decimals (int | Unset):
        fingerprint (str | Unset):
        verified (bool | Unset):
        is_new (bool | Unset):
        holders (int | Unset):
        policy_locked (bool | Unset): Whether more of this token can still be minted. true = proven locked: a native
            minting script that can no longer be satisfied (every path is cut by a time lock already reached), or a Plutus
            policy hand-verified as one-shot. false = proven open: a native script with a path that can still be satisfied
            now. Absent = unknown (an unverified Plutus policy, or a script that could not be fetched or evaluated). Unknown
            is not a sign of either.
        txn_count_24_h (int | Unset):
        maker_count_24_h (int | Unset):
        label (str | Unset):
        sunset (MarketDataTokenSunsetNotice | Unset): The token's issuer has announced it is winding down. Holders
            should redeem or sell before sunsetAt. After it, the aggregator no longer quotes buying the token; selling stays
            open.
        logo (str | Unset):
    """

    asset_id: str | Unset = UNSET
    dex: str | Unset = UNSET
    asset_name_ascii: str | Unset = UNSET
    price_ada: float | Unset = UNSET
    price_usd: float | Unset = UNSET
    price_eur: float | Unset = UNSET
    weighted_price_ada: float | Unset = UNSET
    weighted_price_usd: float | Unset = UNSET
    quarantined: bool | Unset = UNSET
    tvl: float | Unset = UNSET
    volume24h: float | Unset = UNSET
    organic_volume_24_h: float | Unset = UNSET
    volume7d: float | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    first_seen: datetime.datetime | Unset = UNSET
    source: MarketDataTokenPriceSource | Unset = UNSET
    price_source: MarketDataTokenPricePriceSource | Unset = UNSET
    name: str | Unset = UNSET
    ticker: str | Unset = UNSET
    price_change_1_h: float | Unset = UNSET
    price_change_24_h: float | Unset = UNSET
    price_change_7_d: float | Unset = UNSET
    price_change_30_d: float | Unset = UNSET
    price_change_1_h_usd: float | Unset = UNSET
    price_change_24_h_usd: float | Unset = UNSET
    price_change_7_d_usd: float | Unset = UNSET
    price_change_30_d_usd: float | Unset = UNSET
    price_change_1_h_eur: float | Unset = UNSET
    price_change_24_h_eur: float | Unset = UNSET
    price_change_7_d_eur: float | Unset = UNSET
    price_change_30_d_eur: float | Unset = UNSET
    market_cap: float | Unset = UNSET
    market_cap_basis: str | Unset = UNSET
    fdv: float | Unset = UNSET
    volume_24_h_ada: float | Unset = UNSET
    volume_7_d_ada: float | Unset = UNSET
    market_cap_ada: float | Unset = UNSET
    fdv_ada: float | Unset = UNSET
    total_supply: float | Unset = UNSET
    circulating_supply: float | Unset = UNSET
    liquidity: float | Unset = UNSET
    decimals: int | Unset = UNSET
    fingerprint: str | Unset = UNSET
    verified: bool | Unset = UNSET
    is_new: bool | Unset = UNSET
    holders: int | Unset = UNSET
    policy_locked: bool | Unset = UNSET
    txn_count_24_h: int | Unset = UNSET
    maker_count_24_h: int | Unset = UNSET
    label: str | Unset = UNSET
    sunset: MarketDataTokenSunsetNotice | Unset = UNSET
    logo: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        dex = self.dex

        asset_name_ascii = self.asset_name_ascii

        price_ada = self.price_ada

        price_usd = self.price_usd

        price_eur = self.price_eur

        weighted_price_ada = self.weighted_price_ada

        weighted_price_usd = self.weighted_price_usd

        quarantined = self.quarantined

        tvl = self.tvl

        volume24h = self.volume24h

        organic_volume_24_h = self.organic_volume_24_h

        volume7d = self.volume7d

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        first_seen: str | Unset = UNSET
        if not isinstance(self.first_seen, Unset):
            first_seen = self.first_seen.isoformat()

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        price_source: str | Unset = UNSET
        if not isinstance(self.price_source, Unset):
            price_source = self.price_source.value

        name = self.name

        ticker = self.ticker

        price_change_1_h = self.price_change_1_h

        price_change_24_h = self.price_change_24_h

        price_change_7_d = self.price_change_7_d

        price_change_30_d = self.price_change_30_d

        price_change_1_h_usd = self.price_change_1_h_usd

        price_change_24_h_usd = self.price_change_24_h_usd

        price_change_7_d_usd = self.price_change_7_d_usd

        price_change_30_d_usd = self.price_change_30_d_usd

        price_change_1_h_eur = self.price_change_1_h_eur

        price_change_24_h_eur = self.price_change_24_h_eur

        price_change_7_d_eur = self.price_change_7_d_eur

        price_change_30_d_eur = self.price_change_30_d_eur

        market_cap = self.market_cap

        market_cap_basis = self.market_cap_basis

        fdv = self.fdv

        volume_24_h_ada = self.volume_24_h_ada

        volume_7_d_ada = self.volume_7_d_ada

        market_cap_ada = self.market_cap_ada

        fdv_ada = self.fdv_ada

        total_supply = self.total_supply

        circulating_supply = self.circulating_supply

        liquidity = self.liquidity

        decimals = self.decimals

        fingerprint = self.fingerprint

        verified = self.verified

        is_new = self.is_new

        holders = self.holders

        policy_locked = self.policy_locked

        txn_count_24_h = self.txn_count_24_h

        maker_count_24_h = self.maker_count_24_h

        label = self.label

        sunset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sunset, Unset):
            sunset = self.sunset.to_dict()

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
        asset_id = d.pop("assetId", UNSET)

        dex = d.pop("dex", UNSET)

        asset_name_ascii = d.pop("assetNameAscii", UNSET)

        price_ada = d.pop("priceAda", UNSET)

        price_usd = d.pop("priceUsd", UNSET)

        price_eur = d.pop("priceEur", UNSET)

        weighted_price_ada = d.pop("weightedPriceAda", UNSET)

        weighted_price_usd = d.pop("weightedPriceUsd", UNSET)

        quarantined = d.pop("quarantined", UNSET)

        tvl = d.pop("tvl", UNSET)

        volume24h = d.pop("volume24h", UNSET)

        organic_volume_24_h = d.pop("organicVolume24h", UNSET)

        volume7d = d.pop("volume7d", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        _first_seen = d.pop("firstSeen", UNSET)
        first_seen: datetime.datetime | Unset
        if isinstance(_first_seen, Unset):
            first_seen = UNSET
        else:
            first_seen = datetime.datetime.fromisoformat(_first_seen)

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

        name = d.pop("name", UNSET)

        ticker = d.pop("ticker", UNSET)

        price_change_1_h = d.pop("priceChange1h", UNSET)

        price_change_24_h = d.pop("priceChange24h", UNSET)

        price_change_7_d = d.pop("priceChange7d", UNSET)

        price_change_30_d = d.pop("priceChange30d", UNSET)

        price_change_1_h_usd = d.pop("priceChange1hUsd", UNSET)

        price_change_24_h_usd = d.pop("priceChange24hUsd", UNSET)

        price_change_7_d_usd = d.pop("priceChange7dUsd", UNSET)

        price_change_30_d_usd = d.pop("priceChange30dUsd", UNSET)

        price_change_1_h_eur = d.pop("priceChange1hEur", UNSET)

        price_change_24_h_eur = d.pop("priceChange24hEur", UNSET)

        price_change_7_d_eur = d.pop("priceChange7dEur", UNSET)

        price_change_30_d_eur = d.pop("priceChange30dEur", UNSET)

        market_cap = d.pop("marketCap", UNSET)

        market_cap_basis = d.pop("marketCapBasis", UNSET)

        fdv = d.pop("fdv", UNSET)

        volume_24_h_ada = d.pop("volume24hAda", UNSET)

        volume_7_d_ada = d.pop("volume7dAda", UNSET)

        market_cap_ada = d.pop("marketCapAda", UNSET)

        fdv_ada = d.pop("fdvAda", UNSET)

        total_supply = d.pop("totalSupply", UNSET)

        circulating_supply = d.pop("circulatingSupply", UNSET)

        liquidity = d.pop("liquidity", UNSET)

        decimals = d.pop("decimals", UNSET)

        fingerprint = d.pop("fingerprint", UNSET)

        verified = d.pop("verified", UNSET)

        is_new = d.pop("isNew", UNSET)

        holders = d.pop("holders", UNSET)

        policy_locked = d.pop("policyLocked", UNSET)

        txn_count_24_h = d.pop("txnCount24h", UNSET)

        maker_count_24_h = d.pop("makerCount24h", UNSET)

        label = d.pop("label", UNSET)

        _sunset = d.pop("sunset", UNSET)
        sunset: MarketDataTokenSunsetNotice | Unset
        if isinstance(_sunset, Unset):
            sunset = UNSET
        else:
            sunset = MarketDataTokenSunsetNotice.from_dict(_sunset)

        logo = d.pop("logo", UNSET)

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
