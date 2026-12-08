from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reward import Reward
    from ..models.tax_leg_dto import TaxLegDto
    from ..models.trade import Trade
    from ..models.transfer import Transfer


T = TypeVar("T", bound="TaxEventDto")


@_attrs_define
class TaxEventDto:
    """One fact about one wallet: a transaction's fee, deposit, refund, withdrawal, order, transfer or main event, or a
    staking reward.

        Attributes:
            id (None | str | Unset): Stable id, built only from facts that never change: {txHash}:{wallet}:{role} for a
                transaction event; {txHash}:{wallet}:transfer:{counterpartyWallet} for an INTERNAL_TRANSFER;
                reward:{wallet}:{earnedEpoch}:{rewardType}:{poolId} for a reward;
                reward:{wallet}:{earnedEpoch}:{rewardType}:-:{spendableEpoch} for a reward with no pool
            wallet (None | str | Unset): The stake address the event belongs to
            network (None | str | Unset): Always cardano-mainnet Example: cardano-mainnet.
            tx_hash (None | str | Unset): The transaction, or null for a reward
            block_time (None | str | Unset): Block time (ISO 8601, UTC); for a reward, the start of the epoch it became
                spendable Example: 2025-03-01T12:00:00Z.
            block_time_unix (int | None | Unset): blockTime as unix seconds Example: 1740830400.
            slot (int | None | Unset):
            epoch (int | None | Unset):
            type_ (None | str | Unset): TRADE, REWARD, REWARD_WITHDRAWAL, RECEIVE, SEND, INTERNAL_TRANSFER, FEE, DEPOSIT,
                DEPOSIT_REFUND or UNCLASSIFIED Example: TRADE.
            role (None | str | Unset): fee, deposit, refund, withdrawal, order, transfer or main Example: main.
            legs (list[TaxLegDto] | None | Unset):
            trade (None | Trade | Unset): Present on TRADE events only
            reward (None | Reward | Unset): Present on REWARD events only
            transfer (None | Transfer | Unset): Present on INTERNAL_TRANSFER events only
            flags (list[str] | None | Unset): Coverage codes that apply to this event
            classifier_version (int | None | Unset): The classification rules version that produced this event Example: 4.
    """

    id: None | str | Unset = UNSET
    wallet: None | str | Unset = UNSET
    network: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    block_time: None | str | Unset = UNSET
    block_time_unix: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    epoch: int | None | Unset = UNSET
    type_: None | str | Unset = UNSET
    role: None | str | Unset = UNSET
    legs: list[TaxLegDto] | None | Unset = UNSET
    trade: None | Trade | Unset = UNSET
    reward: None | Reward | Unset = UNSET
    transfer: None | Transfer | Unset = UNSET
    flags: list[str] | None | Unset = UNSET
    classifier_version: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.reward import Reward
        from ..models.trade import Trade
        from ..models.transfer import Transfer

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        wallet: None | str | Unset
        if isinstance(self.wallet, Unset):
            wallet = UNSET
        else:
            wallet = self.wallet

        network: None | str | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        else:
            network = self.network

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        block_time: None | str | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        block_time_unix: int | None | Unset
        if isinstance(self.block_time_unix, Unset):
            block_time_unix = UNSET
        else:
            block_time_unix = self.block_time_unix

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        legs: list[dict[str, Any]] | None | Unset
        if isinstance(self.legs, Unset):
            legs = UNSET
        elif isinstance(self.legs, list):
            legs = []
            for legs_type_0_item_data in self.legs:
                legs_type_0_item = legs_type_0_item_data.to_dict()
                legs.append(legs_type_0_item)

        else:
            legs = self.legs

        trade: dict[str, Any] | None | Unset
        if isinstance(self.trade, Unset):
            trade = UNSET
        elif isinstance(self.trade, Trade):
            trade = self.trade.to_dict()
        else:
            trade = self.trade

        reward: dict[str, Any] | None | Unset
        if isinstance(self.reward, Unset):
            reward = UNSET
        elif isinstance(self.reward, Reward):
            reward = self.reward.to_dict()
        else:
            reward = self.reward

        transfer: dict[str, Any] | None | Unset
        if isinstance(self.transfer, Unset):
            transfer = UNSET
        elif isinstance(self.transfer, Transfer):
            transfer = self.transfer.to_dict()
        else:
            transfer = self.transfer

        flags: list[str] | None | Unset
        if isinstance(self.flags, Unset):
            flags = UNSET
        elif isinstance(self.flags, list):
            flags = self.flags

        else:
            flags = self.flags

        classifier_version: int | None | Unset
        if isinstance(self.classifier_version, Unset):
            classifier_version = UNSET
        else:
            classifier_version = self.classifier_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if wallet is not UNSET:
            field_dict["wallet"] = wallet
        if network is not UNSET:
            field_dict["network"] = network
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if block_time_unix is not UNSET:
            field_dict["blockTimeUnix"] = block_time_unix
        if slot is not UNSET:
            field_dict["slot"] = slot
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if type_ is not UNSET:
            field_dict["type"] = type_
        if role is not UNSET:
            field_dict["role"] = role
        if legs is not UNSET:
            field_dict["legs"] = legs
        if trade is not UNSET:
            field_dict["trade"] = trade
        if reward is not UNSET:
            field_dict["reward"] = reward
        if transfer is not UNSET:
            field_dict["transfer"] = transfer
        if flags is not UNSET:
            field_dict["flags"] = flags
        if classifier_version is not UNSET:
            field_dict["classifierVersion"] = classifier_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reward import Reward
        from ..models.tax_leg_dto import TaxLegDto
        from ..models.trade import Trade
        from ..models.transfer import Transfer

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_wallet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wallet = _parse_wallet(d.pop("wallet", UNSET))

        def _parse_network(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_block_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_block_time_unix(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time_unix = _parse_block_time_unix(d.pop("blockTimeUnix", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_legs(data: object) -> list[TaxLegDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                legs_type_0 = []
                _legs_type_0 = data
                for legs_type_0_item_data in _legs_type_0:
                    legs_type_0_item = TaxLegDto.from_dict(legs_type_0_item_data)

                    legs_type_0.append(legs_type_0_item)

                return legs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TaxLegDto] | None | Unset, data)

        legs = _parse_legs(d.pop("legs", UNSET))

        def _parse_trade(data: object) -> None | Trade | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trade_type_0 = Trade.from_dict(data)

                return trade_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Trade | Unset, data)

        trade = _parse_trade(d.pop("trade", UNSET))

        def _parse_reward(data: object) -> None | Reward | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reward_type_0 = Reward.from_dict(data)

                return reward_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Reward | Unset, data)

        reward = _parse_reward(d.pop("reward", UNSET))

        def _parse_transfer(data: object) -> None | Transfer | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                transfer_type_0 = Transfer.from_dict(data)

                return transfer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Transfer | Unset, data)

        transfer = _parse_transfer(d.pop("transfer", UNSET))

        def _parse_flags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                flags_type_0 = cast(list[str], data)

                return flags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        flags = _parse_flags(d.pop("flags", UNSET))

        def _parse_classifier_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        classifier_version = _parse_classifier_version(d.pop("classifierVersion", UNSET))

        tax_event_dto = cls(
            id=id,
            wallet=wallet,
            network=network,
            tx_hash=tx_hash,
            block_time=block_time,
            block_time_unix=block_time_unix,
            slot=slot,
            epoch=epoch,
            type_=type_,
            role=role,
            legs=legs,
            trade=trade,
            reward=reward,
            transfer=transfer,
            flags=flags,
            classifier_version=classifier_version,
        )

        tax_event_dto.additional_properties = d
        return tax_event_dto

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
