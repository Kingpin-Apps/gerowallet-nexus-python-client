from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinBlockDto")


@_attrs_define
class BitcoinBlockDto:
    """Bitcoin block

    Attributes:
        hash_ (None | str | Unset): Block hash
        height (int | None | Unset): Block height
        time (int | None | Unset): Block timestamp (epoch seconds)
        mediantime (int | None | Unset): Median time past (epoch seconds)
        tx_count (int | None | Unset): Number of transactions in this block
        size (int | None | Unset): Block size in bytes
        strippedsize (int | None | Unset): Stripped (witness-stripped) size in bytes
        weight (int | None | Unset): Block weight (BIP141)
        version (int | None | Unset): Block version
        merkleroot (None | str | Unset): Merkle root
        nonce (int | None | Unset): Nonce
        bits (None | str | Unset): Difficulty bits (compact target)
        difficulty (float | None | Unset): Difficulty
        chainwork (None | str | Unset): Chainwork as hex
        previousblockhash (None | str | Unset): Hash of the previous block
        nextblockhash (None | str | Unset): Hash of the next block, if any
        confirmations (int | None | Unset): Number of confirmations
    """

    hash_: None | str | Unset = UNSET
    height: int | None | Unset = UNSET
    time: int | None | Unset = UNSET
    mediantime: int | None | Unset = UNSET
    tx_count: int | None | Unset = UNSET
    size: int | None | Unset = UNSET
    strippedsize: int | None | Unset = UNSET
    weight: int | None | Unset = UNSET
    version: int | None | Unset = UNSET
    merkleroot: None | str | Unset = UNSET
    nonce: int | None | Unset = UNSET
    bits: None | str | Unset = UNSET
    difficulty: float | None | Unset = UNSET
    chainwork: None | str | Unset = UNSET
    previousblockhash: None | str | Unset = UNSET
    nextblockhash: None | str | Unset = UNSET
    confirmations: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        height: int | None | Unset
        if isinstance(self.height, Unset):
            height = UNSET
        else:
            height = self.height

        time: int | None | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        else:
            time = self.time

        mediantime: int | None | Unset
        if isinstance(self.mediantime, Unset):
            mediantime = UNSET
        else:
            mediantime = self.mediantime

        tx_count: int | None | Unset
        if isinstance(self.tx_count, Unset):
            tx_count = UNSET
        else:
            tx_count = self.tx_count

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        strippedsize: int | None | Unset
        if isinstance(self.strippedsize, Unset):
            strippedsize = UNSET
        else:
            strippedsize = self.strippedsize

        weight: int | None | Unset
        if isinstance(self.weight, Unset):
            weight = UNSET
        else:
            weight = self.weight

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        merkleroot: None | str | Unset
        if isinstance(self.merkleroot, Unset):
            merkleroot = UNSET
        else:
            merkleroot = self.merkleroot

        nonce: int | None | Unset
        if isinstance(self.nonce, Unset):
            nonce = UNSET
        else:
            nonce = self.nonce

        bits: None | str | Unset
        if isinstance(self.bits, Unset):
            bits = UNSET
        else:
            bits = self.bits

        difficulty: float | None | Unset
        if isinstance(self.difficulty, Unset):
            difficulty = UNSET
        else:
            difficulty = self.difficulty

        chainwork: None | str | Unset
        if isinstance(self.chainwork, Unset):
            chainwork = UNSET
        else:
            chainwork = self.chainwork

        previousblockhash: None | str | Unset
        if isinstance(self.previousblockhash, Unset):
            previousblockhash = UNSET
        else:
            previousblockhash = self.previousblockhash

        nextblockhash: None | str | Unset
        if isinstance(self.nextblockhash, Unset):
            nextblockhash = UNSET
        else:
            nextblockhash = self.nextblockhash

        confirmations: int | None | Unset
        if isinstance(self.confirmations, Unset):
            confirmations = UNSET
        else:
            confirmations = self.confirmations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if height is not UNSET:
            field_dict["height"] = height
        if time is not UNSET:
            field_dict["time"] = time
        if mediantime is not UNSET:
            field_dict["mediantime"] = mediantime
        if tx_count is not UNSET:
            field_dict["txCount"] = tx_count
        if size is not UNSET:
            field_dict["size"] = size
        if strippedsize is not UNSET:
            field_dict["strippedsize"] = strippedsize
        if weight is not UNSET:
            field_dict["weight"] = weight
        if version is not UNSET:
            field_dict["version"] = version
        if merkleroot is not UNSET:
            field_dict["merkleroot"] = merkleroot
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if bits is not UNSET:
            field_dict["bits"] = bits
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if chainwork is not UNSET:
            field_dict["chainwork"] = chainwork
        if previousblockhash is not UNSET:
            field_dict["previousblockhash"] = previousblockhash
        if nextblockhash is not UNSET:
            field_dict["nextblockhash"] = nextblockhash
        if confirmations is not UNSET:
            field_dict["confirmations"] = confirmations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height = _parse_height(d.pop("height", UNSET))

        def _parse_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))

        def _parse_mediantime(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mediantime = _parse_mediantime(d.pop("mediantime", UNSET))

        def _parse_tx_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_count = _parse_tx_count(d.pop("txCount", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_strippedsize(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        strippedsize = _parse_strippedsize(d.pop("strippedsize", UNSET))

        def _parse_weight(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        weight = _parse_weight(d.pop("weight", UNSET))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_merkleroot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        merkleroot = _parse_merkleroot(d.pop("merkleroot", UNSET))

        def _parse_nonce(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        nonce = _parse_nonce(d.pop("nonce", UNSET))

        def _parse_bits(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bits = _parse_bits(d.pop("bits", UNSET))

        def _parse_difficulty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        difficulty = _parse_difficulty(d.pop("difficulty", UNSET))

        def _parse_chainwork(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chainwork = _parse_chainwork(d.pop("chainwork", UNSET))

        def _parse_previousblockhash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previousblockhash = _parse_previousblockhash(d.pop("previousblockhash", UNSET))

        def _parse_nextblockhash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nextblockhash = _parse_nextblockhash(d.pop("nextblockhash", UNSET))

        def _parse_confirmations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        confirmations = _parse_confirmations(d.pop("confirmations", UNSET))

        bitcoin_block_dto = cls(
            hash_=hash_,
            height=height,
            time=time,
            mediantime=mediantime,
            tx_count=tx_count,
            size=size,
            strippedsize=strippedsize,
            weight=weight,
            version=version,
            merkleroot=merkleroot,
            nonce=nonce,
            bits=bits,
            difficulty=difficulty,
            chainwork=chainwork,
            previousblockhash=previousblockhash,
            nextblockhash=nextblockhash,
            confirmations=confirmations,
        )

        bitcoin_block_dto.additional_properties = d
        return bitcoin_block_dto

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
