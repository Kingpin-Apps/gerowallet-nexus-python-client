from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.real_fi_apy_point import RealFiApyPoint


T = TypeVar("T", bound="RealFiProtocol")


@_attrs_define
class RealFiProtocol:
    """RealFi protocol state, shared by all callers

    Attributes:
        stablecoin_asset_id (str | Unset): Canonical USDr asset id, Cardano Core concatenated form (policyId + assetName
            hex). From RealFi's partner config, else a reviewed constant; null on a network with neither
        mint_bps (int | Unset): Mint fee in basis points Example: 0.
        redeem_bps (int | Unset): Redeem fee in basis points Example: 0.
        mint_min_usd (float | Unset): Minimum mint in USD (a product/UX limit, not an on-chain floor). Null when
            RealFi's partner config cannot be read and no copy from the last hour is held Example: 100.
        redeem_min_usd (float | Unset): Minimum redeem in USD. Null when RealFi's partner config cannot be read and no
            copy from the last hour is held Example: 100.
        current_cooldown_slot (str | Unset): Slot the current cooldown window ends at
        next_cooldown_slot (str | Unset): Slot the next cooldown window ends at; this is what an unstake binds to
        circulating_susdr (str | Unset): sUSDr in circulation, smallest unit
        vault_usdr (str | Unset): USDr backing the vault, smallest unit
        pending_yield (str | Unset): Yield deposited but not yet diffused into the rate, smallest unit
        diffusion_start_unix_milli (str | Unset): Diffusion window start, epoch millis
        diffusion_end_unix_milli (str | Unset): Diffusion window end, epoch millis
        apy_percent (float | Unset): Latest published portfolio APY backing sUSDr, percent (8.38 = 8.38%). Historical
            and gross — always show it with apyAsOf. Null when RealFi publishes none. Example: 8.38.
        apy_as_of (str | Unset): The date apyPercent was published, ISO yyyy-MM-dd. Null with it. Example: 2026-05-08.
        apy_avg_90_percent (float | Unset): Average portfolio APY over the last 90 published days, percent Example:
            8.32.
        apy_history (list[RealFiApyPoint] | Unset): Daily portfolio APY, oldest first, at most 90 days. Empty when
            RealFi publishes none (mainnet before launch reports zeros, which are not treated as data).
    """

    stablecoin_asset_id: str | Unset = UNSET
    mint_bps: int | Unset = UNSET
    redeem_bps: int | Unset = UNSET
    mint_min_usd: float | Unset = UNSET
    redeem_min_usd: float | Unset = UNSET
    current_cooldown_slot: str | Unset = UNSET
    next_cooldown_slot: str | Unset = UNSET
    circulating_susdr: str | Unset = UNSET
    vault_usdr: str | Unset = UNSET
    pending_yield: str | Unset = UNSET
    diffusion_start_unix_milli: str | Unset = UNSET
    diffusion_end_unix_milli: str | Unset = UNSET
    apy_percent: float | Unset = UNSET
    apy_as_of: str | Unset = UNSET
    apy_avg_90_percent: float | Unset = UNSET
    apy_history: list[RealFiApyPoint] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stablecoin_asset_id = self.stablecoin_asset_id

        mint_bps = self.mint_bps

        redeem_bps = self.redeem_bps

        mint_min_usd = self.mint_min_usd

        redeem_min_usd = self.redeem_min_usd

        current_cooldown_slot = self.current_cooldown_slot

        next_cooldown_slot = self.next_cooldown_slot

        circulating_susdr = self.circulating_susdr

        vault_usdr = self.vault_usdr

        pending_yield = self.pending_yield

        diffusion_start_unix_milli = self.diffusion_start_unix_milli

        diffusion_end_unix_milli = self.diffusion_end_unix_milli

        apy_percent = self.apy_percent

        apy_as_of = self.apy_as_of

        apy_avg_90_percent = self.apy_avg_90_percent

        apy_history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.apy_history, Unset):
            apy_history = []
            for apy_history_item_data in self.apy_history:
                apy_history_item = apy_history_item_data.to_dict()
                apy_history.append(apy_history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stablecoin_asset_id is not UNSET:
            field_dict["stablecoinAssetId"] = stablecoin_asset_id
        if mint_bps is not UNSET:
            field_dict["mintBps"] = mint_bps
        if redeem_bps is not UNSET:
            field_dict["redeemBps"] = redeem_bps
        if mint_min_usd is not UNSET:
            field_dict["mintMinUsd"] = mint_min_usd
        if redeem_min_usd is not UNSET:
            field_dict["redeemMinUsd"] = redeem_min_usd
        if current_cooldown_slot is not UNSET:
            field_dict["currentCooldownSlot"] = current_cooldown_slot
        if next_cooldown_slot is not UNSET:
            field_dict["nextCooldownSlot"] = next_cooldown_slot
        if circulating_susdr is not UNSET:
            field_dict["circulatingSusdr"] = circulating_susdr
        if vault_usdr is not UNSET:
            field_dict["vaultUsdr"] = vault_usdr
        if pending_yield is not UNSET:
            field_dict["pendingYield"] = pending_yield
        if diffusion_start_unix_milli is not UNSET:
            field_dict["diffusionStartUnixMilli"] = diffusion_start_unix_milli
        if diffusion_end_unix_milli is not UNSET:
            field_dict["diffusionEndUnixMilli"] = diffusion_end_unix_milli
        if apy_percent is not UNSET:
            field_dict["apyPercent"] = apy_percent
        if apy_as_of is not UNSET:
            field_dict["apyAsOf"] = apy_as_of
        if apy_avg_90_percent is not UNSET:
            field_dict["apyAvg90Percent"] = apy_avg_90_percent
        if apy_history is not UNSET:
            field_dict["apyHistory"] = apy_history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.real_fi_apy_point import RealFiApyPoint

        d = dict(src_dict)
        stablecoin_asset_id = d.pop("stablecoinAssetId", UNSET)

        mint_bps = d.pop("mintBps", UNSET)

        redeem_bps = d.pop("redeemBps", UNSET)

        mint_min_usd = d.pop("mintMinUsd", UNSET)

        redeem_min_usd = d.pop("redeemMinUsd", UNSET)

        current_cooldown_slot = d.pop("currentCooldownSlot", UNSET)

        next_cooldown_slot = d.pop("nextCooldownSlot", UNSET)

        circulating_susdr = d.pop("circulatingSusdr", UNSET)

        vault_usdr = d.pop("vaultUsdr", UNSET)

        pending_yield = d.pop("pendingYield", UNSET)

        diffusion_start_unix_milli = d.pop("diffusionStartUnixMilli", UNSET)

        diffusion_end_unix_milli = d.pop("diffusionEndUnixMilli", UNSET)

        apy_percent = d.pop("apyPercent", UNSET)

        apy_as_of = d.pop("apyAsOf", UNSET)

        apy_avg_90_percent = d.pop("apyAvg90Percent", UNSET)

        _apy_history = d.pop("apyHistory", UNSET)
        apy_history: list[RealFiApyPoint] | Unset = UNSET
        if _apy_history is not UNSET:
            apy_history = []
            for apy_history_item_data in _apy_history:
                apy_history_item = RealFiApyPoint.from_dict(apy_history_item_data)

                apy_history.append(apy_history_item)

        real_fi_protocol = cls(
            stablecoin_asset_id=stablecoin_asset_id,
            mint_bps=mint_bps,
            redeem_bps=redeem_bps,
            mint_min_usd=mint_min_usd,
            redeem_min_usd=redeem_min_usd,
            current_cooldown_slot=current_cooldown_slot,
            next_cooldown_slot=next_cooldown_slot,
            circulating_susdr=circulating_susdr,
            vault_usdr=vault_usdr,
            pending_yield=pending_yield,
            diffusion_start_unix_milli=diffusion_start_unix_milli,
            diffusion_end_unix_milli=diffusion_end_unix_milli,
            apy_percent=apy_percent,
            apy_as_of=apy_as_of,
            apy_avg_90_percent=apy_avg_90_percent,
            apy_history=apy_history,
        )

        real_fi_protocol.additional_properties = d
        return real_fi_protocol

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
