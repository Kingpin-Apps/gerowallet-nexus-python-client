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
        pool_id_bech_32 (None | str | Unset):
        pool_id_hex (None | str | Unset):
        pool_status (None | str | Unset):
        active_epoch_no (int | None | Unset):
        retiring_epoch (int | None | Unset):
        margin_pct (float | None | Unset): Operator margin as a FRACTION, 0.049 = 4.9%. Named *Pct for historical
            reasons; every provider reports it as a fraction.
        fixed_cost (int | None | Unset):
        pledge_declared (int | None | Unset):
        deposit (int | None | Unset):
        reward_addr (None | str | Unset):
        owners (list[str] | None | Unset):
        relays (list[RelayUiDto] | None | Unset):
        meta_url (None | str | Unset):
        meta_hash (None | str | Unset):
        meta_json (Any | None | Unset):
        vrf_key_hash (None | str | Unset):
        op_cert_counter (int | None | Unset):
        block_count (int | None | Unset):
        blocks_minted (int | None | Unset):
        active_stake (int | None | Unset):
        live_stake (int | None | Unset):
        live_pledge (int | None | Unset):
        sigma (float | None | Unset): Active stake share as a FRACTION, 0.0032 = 0.32%.
        live_saturation_pct (float | None | Unset): Live saturation as a PERCENT, 8.30 = 8.30%. Above 100 the pool is
            oversaturated.
        live_stake_pct (float | None | Unset): Live stake share as a PERCENT, 0.34 = 0.34%.
        live_delegators (int | None | Unset):
        ticker (None | str | Unset):
        pool_group (None | str | Unset):
        name (None | str | Unset):
        homepage (None | str | Unset):
        description (None | str | Unset):
        ros (float | None | Unset):
        extended_metadata (Any | None | Unset):
    """

    pool_id_bech_32: None | str | Unset = UNSET
    pool_id_hex: None | str | Unset = UNSET
    pool_status: None | str | Unset = UNSET
    active_epoch_no: int | None | Unset = UNSET
    retiring_epoch: int | None | Unset = UNSET
    margin_pct: float | None | Unset = UNSET
    fixed_cost: int | None | Unset = UNSET
    pledge_declared: int | None | Unset = UNSET
    deposit: int | None | Unset = UNSET
    reward_addr: None | str | Unset = UNSET
    owners: list[str] | None | Unset = UNSET
    relays: list[RelayUiDto] | None | Unset = UNSET
    meta_url: None | str | Unset = UNSET
    meta_hash: None | str | Unset = UNSET
    meta_json: Any | None | Unset = UNSET
    vrf_key_hash: None | str | Unset = UNSET
    op_cert_counter: int | None | Unset = UNSET
    block_count: int | None | Unset = UNSET
    blocks_minted: int | None | Unset = UNSET
    active_stake: int | None | Unset = UNSET
    live_stake: int | None | Unset = UNSET
    live_pledge: int | None | Unset = UNSET
    sigma: float | None | Unset = UNSET
    live_saturation_pct: float | None | Unset = UNSET
    live_stake_pct: float | None | Unset = UNSET
    live_delegators: int | None | Unset = UNSET
    ticker: None | str | Unset = UNSET
    pool_group: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    homepage: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    ros: float | None | Unset = UNSET
    extended_metadata: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id_bech_32: None | str | Unset
        if isinstance(self.pool_id_bech_32, Unset):
            pool_id_bech_32 = UNSET
        else:
            pool_id_bech_32 = self.pool_id_bech_32

        pool_id_hex: None | str | Unset
        if isinstance(self.pool_id_hex, Unset):
            pool_id_hex = UNSET
        else:
            pool_id_hex = self.pool_id_hex

        pool_status: None | str | Unset
        if isinstance(self.pool_status, Unset):
            pool_status = UNSET
        else:
            pool_status = self.pool_status

        active_epoch_no: int | None | Unset
        if isinstance(self.active_epoch_no, Unset):
            active_epoch_no = UNSET
        else:
            active_epoch_no = self.active_epoch_no

        retiring_epoch: int | None | Unset
        if isinstance(self.retiring_epoch, Unset):
            retiring_epoch = UNSET
        else:
            retiring_epoch = self.retiring_epoch

        margin_pct: float | None | Unset
        if isinstance(self.margin_pct, Unset):
            margin_pct = UNSET
        else:
            margin_pct = self.margin_pct

        fixed_cost: int | None | Unset
        if isinstance(self.fixed_cost, Unset):
            fixed_cost = UNSET
        else:
            fixed_cost = self.fixed_cost

        pledge_declared: int | None | Unset
        if isinstance(self.pledge_declared, Unset):
            pledge_declared = UNSET
        else:
            pledge_declared = self.pledge_declared

        deposit: int | None | Unset
        if isinstance(self.deposit, Unset):
            deposit = UNSET
        else:
            deposit = self.deposit

        reward_addr: None | str | Unset
        if isinstance(self.reward_addr, Unset):
            reward_addr = UNSET
        else:
            reward_addr = self.reward_addr

        owners: list[str] | None | Unset
        if isinstance(self.owners, Unset):
            owners = UNSET
        elif isinstance(self.owners, list):
            owners = self.owners

        else:
            owners = self.owners

        relays: list[dict[str, Any]] | None | Unset
        if isinstance(self.relays, Unset):
            relays = UNSET
        elif isinstance(self.relays, list):
            relays = []
            for relays_type_0_item_data in self.relays:
                relays_type_0_item = relays_type_0_item_data.to_dict()
                relays.append(relays_type_0_item)

        else:
            relays = self.relays

        meta_url: None | str | Unset
        if isinstance(self.meta_url, Unset):
            meta_url = UNSET
        else:
            meta_url = self.meta_url

        meta_hash: None | str | Unset
        if isinstance(self.meta_hash, Unset):
            meta_hash = UNSET
        else:
            meta_hash = self.meta_hash

        meta_json: Any | None | Unset
        if isinstance(self.meta_json, Unset):
            meta_json = UNSET
        else:
            meta_json = self.meta_json

        vrf_key_hash: None | str | Unset
        if isinstance(self.vrf_key_hash, Unset):
            vrf_key_hash = UNSET
        else:
            vrf_key_hash = self.vrf_key_hash

        op_cert_counter: int | None | Unset
        if isinstance(self.op_cert_counter, Unset):
            op_cert_counter = UNSET
        else:
            op_cert_counter = self.op_cert_counter

        block_count: int | None | Unset
        if isinstance(self.block_count, Unset):
            block_count = UNSET
        else:
            block_count = self.block_count

        blocks_minted: int | None | Unset
        if isinstance(self.blocks_minted, Unset):
            blocks_minted = UNSET
        else:
            blocks_minted = self.blocks_minted

        active_stake: int | None | Unset
        if isinstance(self.active_stake, Unset):
            active_stake = UNSET
        else:
            active_stake = self.active_stake

        live_stake: int | None | Unset
        if isinstance(self.live_stake, Unset):
            live_stake = UNSET
        else:
            live_stake = self.live_stake

        live_pledge: int | None | Unset
        if isinstance(self.live_pledge, Unset):
            live_pledge = UNSET
        else:
            live_pledge = self.live_pledge

        sigma: float | None | Unset
        if isinstance(self.sigma, Unset):
            sigma = UNSET
        else:
            sigma = self.sigma

        live_saturation_pct: float | None | Unset
        if isinstance(self.live_saturation_pct, Unset):
            live_saturation_pct = UNSET
        else:
            live_saturation_pct = self.live_saturation_pct

        live_stake_pct: float | None | Unset
        if isinstance(self.live_stake_pct, Unset):
            live_stake_pct = UNSET
        else:
            live_stake_pct = self.live_stake_pct

        live_delegators: int | None | Unset
        if isinstance(self.live_delegators, Unset):
            live_delegators = UNSET
        else:
            live_delegators = self.live_delegators

        ticker: None | str | Unset
        if isinstance(self.ticker, Unset):
            ticker = UNSET
        else:
            ticker = self.ticker

        pool_group: None | str | Unset
        if isinstance(self.pool_group, Unset):
            pool_group = UNSET
        else:
            pool_group = self.pool_group

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        homepage: None | str | Unset
        if isinstance(self.homepage, Unset):
            homepage = UNSET
        else:
            homepage = self.homepage

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        ros: float | None | Unset
        if isinstance(self.ros, Unset):
            ros = UNSET
        else:
            ros = self.ros

        extended_metadata: Any | None | Unset
        if isinstance(self.extended_metadata, Unset):
            extended_metadata = UNSET
        else:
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

        def _parse_pool_id_bech_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id_bech_32 = _parse_pool_id_bech_32(d.pop("poolIdBech32", UNSET))

        def _parse_pool_id_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_id_hex = _parse_pool_id_hex(d.pop("poolIdHex", UNSET))

        def _parse_pool_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_status = _parse_pool_status(d.pop("poolStatus", UNSET))

        def _parse_active_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        active_epoch_no = _parse_active_epoch_no(d.pop("activeEpochNo", UNSET))

        def _parse_retiring_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retiring_epoch = _parse_retiring_epoch(d.pop("retiringEpoch", UNSET))

        def _parse_margin_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin_pct = _parse_margin_pct(d.pop("marginPct", UNSET))

        def _parse_fixed_cost(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fixed_cost = _parse_fixed_cost(d.pop("fixedCost", UNSET))

        def _parse_pledge_declared(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pledge_declared = _parse_pledge_declared(d.pop("pledgeDeclared", UNSET))

        def _parse_deposit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deposit = _parse_deposit(d.pop("deposit", UNSET))

        def _parse_reward_addr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_addr = _parse_reward_addr(d.pop("rewardAddr", UNSET))

        def _parse_owners(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                owners_type_0 = cast(list[str], data)

                return owners_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        owners = _parse_owners(d.pop("owners", UNSET))

        def _parse_relays(data: object) -> list[RelayUiDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                relays_type_0 = []
                _relays_type_0 = data
                for relays_type_0_item_data in _relays_type_0:
                    relays_type_0_item = RelayUiDto.from_dict(relays_type_0_item_data)

                    relays_type_0.append(relays_type_0_item)

                return relays_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RelayUiDto] | None | Unset, data)

        relays = _parse_relays(d.pop("relays", UNSET))

        def _parse_meta_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meta_url = _parse_meta_url(d.pop("metaUrl", UNSET))

        def _parse_meta_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meta_hash = _parse_meta_hash(d.pop("metaHash", UNSET))

        def _parse_meta_json(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        meta_json = _parse_meta_json(d.pop("metaJson", UNSET))

        def _parse_vrf_key_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vrf_key_hash = _parse_vrf_key_hash(d.pop("vrfKeyHash", UNSET))

        def _parse_op_cert_counter(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        op_cert_counter = _parse_op_cert_counter(d.pop("opCertCounter", UNSET))

        def _parse_block_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_count = _parse_block_count(d.pop("blockCount", UNSET))

        def _parse_blocks_minted(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        blocks_minted = _parse_blocks_minted(d.pop("blocksMinted", UNSET))

        def _parse_active_stake(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        active_stake = _parse_active_stake(d.pop("activeStake", UNSET))

        def _parse_live_stake(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        live_stake = _parse_live_stake(d.pop("liveStake", UNSET))

        def _parse_live_pledge(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        live_pledge = _parse_live_pledge(d.pop("livePledge", UNSET))

        def _parse_sigma(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sigma = _parse_sigma(d.pop("sigma", UNSET))

        def _parse_live_saturation_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        live_saturation_pct = _parse_live_saturation_pct(d.pop("liveSaturationPct", UNSET))

        def _parse_live_stake_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        live_stake_pct = _parse_live_stake_pct(d.pop("liveStakePct", UNSET))

        def _parse_live_delegators(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        live_delegators = _parse_live_delegators(d.pop("liveDelegators", UNSET))

        def _parse_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticker = _parse_ticker(d.pop("ticker", UNSET))

        def _parse_pool_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_group = _parse_pool_group(d.pop("poolGroup", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_homepage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        homepage = _parse_homepage(d.pop("homepage", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_ros(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ros = _parse_ros(d.pop("ros", UNSET))

        def _parse_extended_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        extended_metadata = _parse_extended_metadata(d.pop("extendedMetadata", UNSET))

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
