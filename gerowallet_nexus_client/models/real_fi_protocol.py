from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        stablecoin_asset_id (None | str | Unset): Canonical USDr asset id, Cardano Core concatenated form (policyId +
            assetName hex). From RealFi's partner config, else a reviewed constant; null on a network with neither
        mint_bps (int | None | Unset): Mint fee in basis points Example: 0.
        redeem_bps (int | None | Unset): Redeem fee in basis points Example: 0.
        mint_min_usd (float | None | Unset): Minimum mint in USD (a product/UX limit, not an on-chain floor). Null when
            RealFi's partner config cannot be read and no copy from the last hour is held Example: 100.
        redeem_min_usd (float | None | Unset): Minimum redeem in USD. Null when RealFi's partner config cannot be read
            and no copy from the last hour is held Example: 100.
        current_cooldown_slot (None | str | Unset): Slot the current cooldown window ends at
        next_cooldown_slot (None | str | Unset): Slot the next cooldown window ends at; this is what an unstake binds to
        circulating_susdr (None | str | Unset): sUSDr in circulation, smallest unit
        vault_usdr (None | str | Unset): USDr backing the vault, smallest unit
        pending_yield (None | str | Unset): Yield deposited but not yet diffused into the rate, smallest unit
        diffusion_start_unix_milli (None | str | Unset): Diffusion window start, epoch millis
        diffusion_end_unix_milli (None | str | Unset): Diffusion window end, epoch millis
        apy_percent (float | None | Unset): Latest published portfolio APY backing sUSDr, percent (8.38 = 8.38%).
            Historical and gross — always show it with apyAsOf. Null when RealFi publishes none. Example: 8.38.
        apy_as_of (None | str | Unset): The date apyPercent was published, ISO yyyy-MM-dd. Null with it. Example:
            2026-05-08.
        apy_avg_90_percent (float | None | Unset): Average portfolio APY over the last 90 published days, percent
            Example: 8.32.
        apy_history (list[RealFiApyPoint] | None | Unset): Daily portfolio APY, oldest first, at most 90 days. Empty
            when RealFi publishes none (mainnet before launch reports zeros, which are not treated as data).
    """

    stablecoin_asset_id: None | str | Unset = UNSET
    mint_bps: int | None | Unset = UNSET
    redeem_bps: int | None | Unset = UNSET
    mint_min_usd: float | None | Unset = UNSET
    redeem_min_usd: float | None | Unset = UNSET
    current_cooldown_slot: None | str | Unset = UNSET
    next_cooldown_slot: None | str | Unset = UNSET
    circulating_susdr: None | str | Unset = UNSET
    vault_usdr: None | str | Unset = UNSET
    pending_yield: None | str | Unset = UNSET
    diffusion_start_unix_milli: None | str | Unset = UNSET
    diffusion_end_unix_milli: None | str | Unset = UNSET
    apy_percent: float | None | Unset = UNSET
    apy_as_of: None | str | Unset = UNSET
    apy_avg_90_percent: float | None | Unset = UNSET
    apy_history: list[RealFiApyPoint] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stablecoin_asset_id: None | str | Unset
        if isinstance(self.stablecoin_asset_id, Unset):
            stablecoin_asset_id = UNSET
        else:
            stablecoin_asset_id = self.stablecoin_asset_id

        mint_bps: int | None | Unset
        if isinstance(self.mint_bps, Unset):
            mint_bps = UNSET
        else:
            mint_bps = self.mint_bps

        redeem_bps: int | None | Unset
        if isinstance(self.redeem_bps, Unset):
            redeem_bps = UNSET
        else:
            redeem_bps = self.redeem_bps

        mint_min_usd: float | None | Unset
        if isinstance(self.mint_min_usd, Unset):
            mint_min_usd = UNSET
        else:
            mint_min_usd = self.mint_min_usd

        redeem_min_usd: float | None | Unset
        if isinstance(self.redeem_min_usd, Unset):
            redeem_min_usd = UNSET
        else:
            redeem_min_usd = self.redeem_min_usd

        current_cooldown_slot: None | str | Unset
        if isinstance(self.current_cooldown_slot, Unset):
            current_cooldown_slot = UNSET
        else:
            current_cooldown_slot = self.current_cooldown_slot

        next_cooldown_slot: None | str | Unset
        if isinstance(self.next_cooldown_slot, Unset):
            next_cooldown_slot = UNSET
        else:
            next_cooldown_slot = self.next_cooldown_slot

        circulating_susdr: None | str | Unset
        if isinstance(self.circulating_susdr, Unset):
            circulating_susdr = UNSET
        else:
            circulating_susdr = self.circulating_susdr

        vault_usdr: None | str | Unset
        if isinstance(self.vault_usdr, Unset):
            vault_usdr = UNSET
        else:
            vault_usdr = self.vault_usdr

        pending_yield: None | str | Unset
        if isinstance(self.pending_yield, Unset):
            pending_yield = UNSET
        else:
            pending_yield = self.pending_yield

        diffusion_start_unix_milli: None | str | Unset
        if isinstance(self.diffusion_start_unix_milli, Unset):
            diffusion_start_unix_milli = UNSET
        else:
            diffusion_start_unix_milli = self.diffusion_start_unix_milli

        diffusion_end_unix_milli: None | str | Unset
        if isinstance(self.diffusion_end_unix_milli, Unset):
            diffusion_end_unix_milli = UNSET
        else:
            diffusion_end_unix_milli = self.diffusion_end_unix_milli

        apy_percent: float | None | Unset
        if isinstance(self.apy_percent, Unset):
            apy_percent = UNSET
        else:
            apy_percent = self.apy_percent

        apy_as_of: None | str | Unset
        if isinstance(self.apy_as_of, Unset):
            apy_as_of = UNSET
        else:
            apy_as_of = self.apy_as_of

        apy_avg_90_percent: float | None | Unset
        if isinstance(self.apy_avg_90_percent, Unset):
            apy_avg_90_percent = UNSET
        else:
            apy_avg_90_percent = self.apy_avg_90_percent

        apy_history: list[dict[str, Any]] | None | Unset
        if isinstance(self.apy_history, Unset):
            apy_history = UNSET
        elif isinstance(self.apy_history, list):
            apy_history = []
            for apy_history_type_0_item_data in self.apy_history:
                apy_history_type_0_item = apy_history_type_0_item_data.to_dict()
                apy_history.append(apy_history_type_0_item)

        else:
            apy_history = self.apy_history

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

        def _parse_stablecoin_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stablecoin_asset_id = _parse_stablecoin_asset_id(d.pop("stablecoinAssetId", UNSET))

        def _parse_mint_bps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mint_bps = _parse_mint_bps(d.pop("mintBps", UNSET))

        def _parse_redeem_bps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        redeem_bps = _parse_redeem_bps(d.pop("redeemBps", UNSET))

        def _parse_mint_min_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mint_min_usd = _parse_mint_min_usd(d.pop("mintMinUsd", UNSET))

        def _parse_redeem_min_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        redeem_min_usd = _parse_redeem_min_usd(d.pop("redeemMinUsd", UNSET))

        def _parse_current_cooldown_slot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        current_cooldown_slot = _parse_current_cooldown_slot(d.pop("currentCooldownSlot", UNSET))

        def _parse_next_cooldown_slot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cooldown_slot = _parse_next_cooldown_slot(d.pop("nextCooldownSlot", UNSET))

        def _parse_circulating_susdr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        circulating_susdr = _parse_circulating_susdr(d.pop("circulatingSusdr", UNSET))

        def _parse_vault_usdr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vault_usdr = _parse_vault_usdr(d.pop("vaultUsdr", UNSET))

        def _parse_pending_yield(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pending_yield = _parse_pending_yield(d.pop("pendingYield", UNSET))

        def _parse_diffusion_start_unix_milli(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        diffusion_start_unix_milli = _parse_diffusion_start_unix_milli(d.pop("diffusionStartUnixMilli", UNSET))

        def _parse_diffusion_end_unix_milli(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        diffusion_end_unix_milli = _parse_diffusion_end_unix_milli(d.pop("diffusionEndUnixMilli", UNSET))

        def _parse_apy_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        apy_percent = _parse_apy_percent(d.pop("apyPercent", UNSET))

        def _parse_apy_as_of(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        apy_as_of = _parse_apy_as_of(d.pop("apyAsOf", UNSET))

        def _parse_apy_avg_90_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        apy_avg_90_percent = _parse_apy_avg_90_percent(d.pop("apyAvg90Percent", UNSET))

        def _parse_apy_history(data: object) -> list[RealFiApyPoint] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                apy_history_type_0 = []
                _apy_history_type_0 = data
                for apy_history_type_0_item_data in _apy_history_type_0:
                    apy_history_type_0_item = RealFiApyPoint.from_dict(apy_history_type_0_item_data)

                    apy_history_type_0.append(apy_history_type_0_item)

                return apy_history_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RealFiApyPoint] | None | Unset, data)

        apy_history = _parse_apy_history(d.pop("apyHistory", UNSET))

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
