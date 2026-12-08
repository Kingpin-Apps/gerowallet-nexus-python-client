from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.relay_ui_dto import RelayUiDto


T = TypeVar("T", bound="PoolDto")


@_attrs_define
class PoolDto:
    """
    Attributes:
        pool_id_bech_32 (str | Unset):
        pool_id_hex (str | Unset):
        pool_status (str | Unset):
        active_epoch_no (int | Unset):
        retiring_epoch (int | Unset):
        margin_pct (float | Unset): Operator margin as a FRACTION, 0.049 = 4.9%. Named *Pct for historical reasons;
            every provider reports it as a fraction.
        fixed_cost (int | Unset):
        pledge_declared (int | Unset):
        deposit (int | Unset):
        reward_addr (str | Unset):
        owners (list[str] | Unset):
        relays (list[RelayUiDto] | Unset):
        meta_url (str | Unset):
        meta_hash (str | Unset):
        meta_json (Any | Unset):
        vrf_key_hash (str | Unset):
        op_cert_counter (int | Unset):
        block_count (int | Unset):
        blocks_minted (int | Unset):
        active_stake (int | Unset):
        live_stake (int | Unset):
        live_pledge (int | Unset):
        sigma (float | Unset): Active stake share as a FRACTION, 0.0032 = 0.32%.
        live_saturation_pct (float | Unset): Live saturation as a PERCENT, 8.30 = 8.30%. Above 100 the pool is
            oversaturated.
        live_stake_pct (float | Unset): Live stake share as a PERCENT, 0.34 = 0.34%.
        live_delegators (int | Unset):
        ticker (str | Unset):
        pool_group (str | Unset):
        name (str | Unset):
        homepage (str | Unset):
        description (str | Unset):
        ros (float | Unset):
        extended_metadata (Any | Unset):
    """

    pool_id_bech_32: str | Unset = UNSET
    pool_id_hex: str | Unset = UNSET
    pool_status: str | Unset = UNSET
    active_epoch_no: int | Unset = UNSET
    retiring_epoch: int | Unset = UNSET
    margin_pct: float | Unset = UNSET
    fixed_cost: int | Unset = UNSET
    pledge_declared: int | Unset = UNSET
    deposit: int | Unset = UNSET
    reward_addr: str | Unset = UNSET
    owners: list[str] | Unset = UNSET
    relays: list[RelayUiDto] | Unset = UNSET
    meta_url: str | Unset = UNSET
    meta_hash: str | Unset = UNSET
    meta_json: Any | Unset = UNSET
    vrf_key_hash: str | Unset = UNSET
    op_cert_counter: int | Unset = UNSET
    block_count: int | Unset = UNSET
    blocks_minted: int | Unset = UNSET
    active_stake: int | Unset = UNSET
    live_stake: int | Unset = UNSET
    live_pledge: int | Unset = UNSET
    sigma: float | Unset = UNSET
    live_saturation_pct: float | Unset = UNSET
    live_stake_pct: float | Unset = UNSET
    live_delegators: int | Unset = UNSET
    ticker: str | Unset = UNSET
    pool_group: str | Unset = UNSET
    name: str | Unset = UNSET
    homepage: str | Unset = UNSET
    description: str | Unset = UNSET
    ros: float | Unset = UNSET
    extended_metadata: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id_bech_32 = self.pool_id_bech_32

        pool_id_hex = self.pool_id_hex

        pool_status = self.pool_status

        active_epoch_no = self.active_epoch_no

        retiring_epoch = self.retiring_epoch

        margin_pct = self.margin_pct

        fixed_cost = self.fixed_cost

        pledge_declared = self.pledge_declared

        deposit = self.deposit

        reward_addr = self.reward_addr

        owners: list[str] | Unset = UNSET
        if not isinstance(self.owners, Unset):
            owners = self.owners

        relays: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.relays, Unset):
            relays = []
            for relays_item_data in self.relays:
                relays_item = relays_item_data.to_dict()
                relays.append(relays_item)

        meta_url = self.meta_url

        meta_hash = self.meta_hash

        meta_json = self.meta_json

        vrf_key_hash = self.vrf_key_hash

        op_cert_counter = self.op_cert_counter

        block_count = self.block_count

        blocks_minted = self.blocks_minted

        active_stake = self.active_stake

        live_stake = self.live_stake

        live_pledge = self.live_pledge

        sigma = self.sigma

        live_saturation_pct = self.live_saturation_pct

        live_stake_pct = self.live_stake_pct

        live_delegators = self.live_delegators

        ticker = self.ticker

        pool_group = self.pool_group

        name = self.name

        homepage = self.homepage

        description = self.description

        ros = self.ros

        extended_metadata = self.extended_metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id_bech_32 is not UNSET:
            field_dict["poolIdBech32"] = pool_id_bech_32
        if pool_id_hex is not UNSET:
            field_dict["poolIdHex"] = pool_id_hex
        if pool_status is not UNSET:
            field_dict["poolStatus"] = pool_status
        if active_epoch_no is not UNSET:
            field_dict["activeEpochNo"] = active_epoch_no
        if retiring_epoch is not UNSET:
            field_dict["retiringEpoch"] = retiring_epoch
        if margin_pct is not UNSET:
            field_dict["marginPct"] = margin_pct
        if fixed_cost is not UNSET:
            field_dict["fixedCost"] = fixed_cost
        if pledge_declared is not UNSET:
            field_dict["pledgeDeclared"] = pledge_declared
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if reward_addr is not UNSET:
            field_dict["rewardAddr"] = reward_addr
        if owners is not UNSET:
            field_dict["owners"] = owners
        if relays is not UNSET:
            field_dict["relays"] = relays
        if meta_url is not UNSET:
            field_dict["metaUrl"] = meta_url
        if meta_hash is not UNSET:
            field_dict["metaHash"] = meta_hash
        if meta_json is not UNSET:
            field_dict["metaJson"] = meta_json
        if vrf_key_hash is not UNSET:
            field_dict["vrfKeyHash"] = vrf_key_hash
        if op_cert_counter is not UNSET:
            field_dict["opCertCounter"] = op_cert_counter
        if block_count is not UNSET:
            field_dict["blockCount"] = block_count
        if blocks_minted is not UNSET:
            field_dict["blocksMinted"] = blocks_minted
        if active_stake is not UNSET:
            field_dict["activeStake"] = active_stake
        if live_stake is not UNSET:
            field_dict["liveStake"] = live_stake
        if live_pledge is not UNSET:
            field_dict["livePledge"] = live_pledge
        if sigma is not UNSET:
            field_dict["sigma"] = sigma
        if live_saturation_pct is not UNSET:
            field_dict["liveSaturationPct"] = live_saturation_pct
        if live_stake_pct is not UNSET:
            field_dict["liveStakePct"] = live_stake_pct
        if live_delegators is not UNSET:
            field_dict["liveDelegators"] = live_delegators
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if pool_group is not UNSET:
            field_dict["poolGroup"] = pool_group
        if name is not UNSET:
            field_dict["name"] = name
        if homepage is not UNSET:
            field_dict["homepage"] = homepage
        if description is not UNSET:
            field_dict["description"] = description
        if ros is not UNSET:
            field_dict["ros"] = ros
        if extended_metadata is not UNSET:
            field_dict["extendedMetadata"] = extended_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.relay_ui_dto import RelayUiDto

        d = dict(src_dict)
        pool_id_bech_32 = d.pop("poolIdBech32", UNSET)

        pool_id_hex = d.pop("poolIdHex", UNSET)

        pool_status = d.pop("poolStatus", UNSET)

        active_epoch_no = d.pop("activeEpochNo", UNSET)

        retiring_epoch = d.pop("retiringEpoch", UNSET)

        margin_pct = d.pop("marginPct", UNSET)

        fixed_cost = d.pop("fixedCost", UNSET)

        pledge_declared = d.pop("pledgeDeclared", UNSET)

        deposit = d.pop("deposit", UNSET)

        reward_addr = d.pop("rewardAddr", UNSET)

        owners = cast(list[str], d.pop("owners", UNSET))

        _relays = d.pop("relays", UNSET)
        relays: list[RelayUiDto] | Unset = UNSET
        if _relays is not UNSET:
            relays = []
            for relays_item_data in _relays:
                relays_item = RelayUiDto.from_dict(relays_item_data)

                relays.append(relays_item)

        meta_url = d.pop("metaUrl", UNSET)

        meta_hash = d.pop("metaHash", UNSET)

        meta_json = d.pop("metaJson", UNSET)

        vrf_key_hash = d.pop("vrfKeyHash", UNSET)

        op_cert_counter = d.pop("opCertCounter", UNSET)

        block_count = d.pop("blockCount", UNSET)

        blocks_minted = d.pop("blocksMinted", UNSET)

        active_stake = d.pop("activeStake", UNSET)

        live_stake = d.pop("liveStake", UNSET)

        live_pledge = d.pop("livePledge", UNSET)

        sigma = d.pop("sigma", UNSET)

        live_saturation_pct = d.pop("liveSaturationPct", UNSET)

        live_stake_pct = d.pop("liveStakePct", UNSET)

        live_delegators = d.pop("liveDelegators", UNSET)

        ticker = d.pop("ticker", UNSET)

        pool_group = d.pop("poolGroup", UNSET)

        name = d.pop("name", UNSET)

        homepage = d.pop("homepage", UNSET)

        description = d.pop("description", UNSET)

        ros = d.pop("ros", UNSET)

        extended_metadata = d.pop("extendedMetadata", UNSET)

        pool_dto = cls(
            pool_id_bech_32=pool_id_bech_32,
            pool_id_hex=pool_id_hex,
            pool_status=pool_status,
            active_epoch_no=active_epoch_no,
            retiring_epoch=retiring_epoch,
            margin_pct=margin_pct,
            fixed_cost=fixed_cost,
            pledge_declared=pledge_declared,
            deposit=deposit,
            reward_addr=reward_addr,
            owners=owners,
            relays=relays,
            meta_url=meta_url,
            meta_hash=meta_hash,
            meta_json=meta_json,
            vrf_key_hash=vrf_key_hash,
            op_cert_counter=op_cert_counter,
            block_count=block_count,
            blocks_minted=blocks_minted,
            active_stake=active_stake,
            live_stake=live_stake,
            live_pledge=live_pledge,
            sigma=sigma,
            live_saturation_pct=live_saturation_pct,
            live_stake_pct=live_stake_pct,
            live_delegators=live_delegators,
            ticker=ticker,
            pool_group=pool_group,
            name=name,
            homepage=homepage,
            description=description,
            ros=ros,
            extended_metadata=extended_metadata,
        )

        pool_dto.additional_properties = d
        return pool_dto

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
