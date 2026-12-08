from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinChainTipDto")


@_attrs_define
class BitcoinChainTipDto:
    """Bitcoin chain tip and sync state

    Attributes:
        chain (None | str | Unset): Network identifier (main, test, signet, regtest, testnet4)
        blocks (int | None | Unset): Block height of the local best chain
        headers (int | None | Unset): Header height (may be ahead of blocks during sync)
        bestblockhash (None | str | Unset): Best block hash
        time (int | None | Unset): Block timestamp at the tip (epoch seconds)
        difficulty (float | None | Unset): Difficulty at the tip
        verificationprogress (float | None | Unset): Estimated proportion of chain verified, 0..1
        initialblockdownload (bool | None | Unset): True while the node is in initial block download
        chainwork (None | str | Unset): Cumulative chainwork as hex
        pruned (bool | None | Unset): Whether bitcoind is pruned
    """

    chain: None | str | Unset = UNSET
    blocks: int | None | Unset = UNSET
    headers: int | None | Unset = UNSET
    bestblockhash: None | str | Unset = UNSET
    time: int | None | Unset = UNSET
    difficulty: float | None | Unset = UNSET
    verificationprogress: float | None | Unset = UNSET
    initialblockdownload: bool | None | Unset = UNSET
    chainwork: None | str | Unset = UNSET
    pruned: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chain: None | str | Unset
        if isinstance(self.chain, Unset):
            chain = UNSET
        else:
            chain = self.chain

        blocks: int | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        else:
            blocks = self.blocks

        headers: int | None | Unset
        if isinstance(self.headers, Unset):
            headers = UNSET
        else:
            headers = self.headers

        bestblockhash: None | str | Unset
        if isinstance(self.bestblockhash, Unset):
            bestblockhash = UNSET
        else:
            bestblockhash = self.bestblockhash

        time: int | None | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        else:
            time = self.time

        difficulty: float | None | Unset
        if isinstance(self.difficulty, Unset):
            difficulty = UNSET
        else:
            difficulty = self.difficulty

        verificationprogress: float | None | Unset
        if isinstance(self.verificationprogress, Unset):
            verificationprogress = UNSET
        else:
            verificationprogress = self.verificationprogress

        initialblockdownload: bool | None | Unset
        if isinstance(self.initialblockdownload, Unset):
            initialblockdownload = UNSET
        else:
            initialblockdownload = self.initialblockdownload

        chainwork: None | str | Unset
        if isinstance(self.chainwork, Unset):
            chainwork = UNSET
        else:
            chainwork = self.chainwork

        pruned: bool | None | Unset
        if isinstance(self.pruned, Unset):
            pruned = UNSET
        else:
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

        def _parse_chain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chain = _parse_chain(d.pop("chain", UNSET))

        def _parse_blocks(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))

        def _parse_headers(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        headers = _parse_headers(d.pop("headers", UNSET))

        def _parse_bestblockhash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bestblockhash = _parse_bestblockhash(d.pop("bestblockhash", UNSET))

        def _parse_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))

        def _parse_difficulty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        difficulty = _parse_difficulty(d.pop("difficulty", UNSET))

        def _parse_verificationprogress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        verificationprogress = _parse_verificationprogress(d.pop("verificationprogress", UNSET))

        def _parse_initialblockdownload(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        initialblockdownload = _parse_initialblockdownload(d.pop("initialblockdownload", UNSET))

        def _parse_chainwork(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chainwork = _parse_chainwork(d.pop("chainwork", UNSET))

        def _parse_pruned(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        pruned = _parse_pruned(d.pop("pruned", UNSET))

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
