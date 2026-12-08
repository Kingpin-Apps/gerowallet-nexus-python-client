from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinChainTipDto")


@_attrs_define
class BitcoinChainTipDto:
    """Bitcoin chain tip and sync state

    Attributes:
        chain (str | Unset): Network identifier (main, test, signet, regtest, testnet4)
        blocks (int | Unset): Block height of the local best chain
        headers (int | Unset): Header height (may be ahead of blocks during sync)
        bestblockhash (str | Unset): Best block hash
        time (int | Unset): Block timestamp at the tip (epoch seconds)
        difficulty (float | Unset): Difficulty at the tip
        verificationprogress (float | Unset): Estimated proportion of chain verified, 0..1
        initialblockdownload (bool | Unset): True while the node is in initial block download
        chainwork (str | Unset): Cumulative chainwork as hex
        pruned (bool | Unset): Whether bitcoind is pruned
    """

    chain: str | Unset = UNSET
    blocks: int | Unset = UNSET
    headers: int | Unset = UNSET
    bestblockhash: str | Unset = UNSET
    time: int | Unset = UNSET
    difficulty: float | Unset = UNSET
    verificationprogress: float | Unset = UNSET
    initialblockdownload: bool | Unset = UNSET
    chainwork: str | Unset = UNSET
    pruned: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chain = self.chain

        blocks = self.blocks

        headers = self.headers

        bestblockhash = self.bestblockhash

        time = self.time

        difficulty = self.difficulty

        verificationprogress = self.verificationprogress

        initialblockdownload = self.initialblockdownload

        chainwork = self.chainwork

        pruned = self.pruned

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chain is not UNSET:
            field_dict["chain"] = chain
        if blocks is not UNSET:
            field_dict["blocks"] = blocks
        if headers is not UNSET:
            field_dict["headers"] = headers
        if bestblockhash is not UNSET:
            field_dict["bestblockhash"] = bestblockhash
        if time is not UNSET:
            field_dict["time"] = time
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if verificationprogress is not UNSET:
            field_dict["verificationprogress"] = verificationprogress
        if initialblockdownload is not UNSET:
            field_dict["initialblockdownload"] = initialblockdownload
        if chainwork is not UNSET:
            field_dict["chainwork"] = chainwork
        if pruned is not UNSET:
            field_dict["pruned"] = pruned

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chain = d.pop("chain", UNSET)

        blocks = d.pop("blocks", UNSET)

        headers = d.pop("headers", UNSET)

        bestblockhash = d.pop("bestblockhash", UNSET)

        time = d.pop("time", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        verificationprogress = d.pop("verificationprogress", UNSET)

        initialblockdownload = d.pop("initialblockdownload", UNSET)

        chainwork = d.pop("chainwork", UNSET)

        pruned = d.pop("pruned", UNSET)

        bitcoin_chain_tip_dto = cls(
            chain=chain,
            blocks=blocks,
            headers=headers,
            bestblockhash=bestblockhash,
            time=time,
            difficulty=difficulty,
            verificationprogress=verificationprogress,
            initialblockdownload=initialblockdownload,
            chainwork=chainwork,
            pruned=pruned,
        )

        bitcoin_chain_tip_dto.additional_properties = d
        return bitcoin_chain_tip_dto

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
