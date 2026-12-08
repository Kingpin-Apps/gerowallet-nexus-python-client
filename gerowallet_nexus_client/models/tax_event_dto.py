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
            id (str | Unset): Stable id, built only from facts that never change: {txHash}:{wallet}:{role} for a transaction
                event; {txHash}:{wallet}:transfer:{counterpartyWallet} for an INTERNAL_TRANSFER;
                reward:{wallet}:{earnedEpoch}:{rewardType}:{poolId} for a reward;
                reward:{wallet}:{earnedEpoch}:{rewardType}:-:{spendableEpoch} for a reward with no pool
            wallet (str | Unset): The stake address the event belongs to
            network (str | Unset): Always cardano-mainnet Example: cardano-mainnet.
            tx_hash (None | str | Unset): The transaction, or null for a reward
            block_time (str | Unset): Block time (ISO 8601, UTC); for a reward, the start of the epoch it became spendable
                Example: 2025-03-01T12:00:00Z.
            block_time_unix (int | Unset): blockTime as unix seconds Example: 1740830400.
            slot (int | Unset):
            epoch (int | Unset):
            type_ (str | Unset): TRADE, REWARD, REWARD_WITHDRAWAL, RECEIVE, SEND, INTERNAL_TRANSFER, FEE, DEPOSIT,
                DEPOSIT_REFUND or UNCLASSIFIED Example: TRADE.
            role (str | Unset): fee, deposit, refund, withdrawal, order, transfer or main Example: main.
            legs (list[TaxLegDto] | Unset):
            trade (Trade | Unset):
            reward (Reward | Unset):
            transfer (Transfer | Unset):
            flags (list[str] | Unset): Coverage codes that apply to this event
            classifier_version (int | Unset): The classification rules version that produced this event Example: 4.
    """

    id: str | Unset = UNSET
    wallet: str | Unset = UNSET
    network: str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    block_time: str | Unset = UNSET
    block_time_unix: int | Unset = UNSET
    slot: int | Unset = UNSET
    epoch: int | Unset = UNSET
    type_: str | Unset = UNSET
    role: str | Unset = UNSET
    legs: list[TaxLegDto] | Unset = UNSET
    trade: Trade | Unset = UNSET
    reward: Reward | Unset = UNSET
    transfer: Transfer | Unset = UNSET
    flags: list[str] | Unset = UNSET
    classifier_version: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        wallet = self.wallet

        network = self.network

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        block_time = self.block_time

        block_time_unix = self.block_time_unix

        slot = self.slot

        epoch = self.epoch

        type_ = self.type_

        role = self.role

        legs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.legs, Unset):
            legs = []
            for legs_item_data in self.legs:
                legs_item = legs_item_data.to_dict()
                legs.append(legs_item)

        trade: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trade, Unset):
            trade = self.trade.to_dict()

        reward: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reward, Unset):
            reward = self.reward.to_dict()

        transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer, Unset):
            transfer = self.transfer.to_dict()

        flags: list[str] | Unset = UNSET
        if not isinstance(self.flags, Unset):
            flags = self.flags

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
        id = d.pop("id", UNSET)

        wallet = d.pop("wallet", UNSET)

        network = d.pop("network", UNSET)

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        block_time = d.pop("blockTime", UNSET)

        block_time_unix = d.pop("blockTimeUnix", UNSET)

        slot = d.pop("slot", UNSET)

        epoch = d.pop("epoch", UNSET)

        type_ = d.pop("type", UNSET)

        role = d.pop("role", UNSET)

        _legs = d.pop("legs", UNSET)
        legs: list[TaxLegDto] | Unset = UNSET
        if _legs is not UNSET:
            legs = []
            for legs_item_data in _legs:
                legs_item = TaxLegDto.from_dict(legs_item_data)

                legs.append(legs_item)

        _trade = d.pop("trade", UNSET)
        trade: Trade | Unset
        if isinstance(_trade, Unset):
            trade = UNSET
        else:
            trade = Trade.from_dict(_trade)

        _reward = d.pop("reward", UNSET)
        reward: Reward | Unset
        if isinstance(_reward, Unset):
            reward = UNSET
        else:
            reward = Reward.from_dict(_reward)

        _transfer = d.pop("transfer", UNSET)
        transfer: Transfer | Unset
        if isinstance(_transfer, Unset):
            transfer = UNSET
        else:
            transfer = Transfer.from_dict(_transfer)

        flags = cast(list[str], d.pop("flags", UNSET))

        classifier_version = d.pop("classifierVersion", UNSET)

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
