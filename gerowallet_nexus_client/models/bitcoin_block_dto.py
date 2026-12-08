from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinBlockDto")


@_attrs_define
class BitcoinBlockDto:
    """Bitcoin block

    Attributes:
        hash_ (str | Unset): Block hash
        height (int | Unset): Block height
        time (int | Unset): Block timestamp (epoch seconds)
        mediantime (int | Unset): Median time past (epoch seconds)
        tx_count (int | Unset): Number of transactions in this block
        size (int | Unset): Block size in bytes
        strippedsize (int | Unset): Stripped (witness-stripped) size in bytes
        weight (int | Unset): Block weight (BIP141)
        version (int | Unset): Block version
        merkleroot (str | Unset): Merkle root
        nonce (int | Unset): Nonce
        bits (str | Unset): Difficulty bits (compact target)
        difficulty (float | Unset): Difficulty
        chainwork (str | Unset): Chainwork as hex
        previousblockhash (str | Unset): Hash of the previous block
        nextblockhash (str | Unset): Hash of the next block, if any
        confirmations (int | Unset): Number of confirmations
    """

    hash_: str | Unset = UNSET
    height: int | Unset = UNSET
    time: int | Unset = UNSET
    mediantime: int | Unset = UNSET
    tx_count: int | Unset = UNSET
    size: int | Unset = UNSET
    strippedsize: int | Unset = UNSET
    weight: int | Unset = UNSET
    version: int | Unset = UNSET
    merkleroot: str | Unset = UNSET
    nonce: int | Unset = UNSET
    bits: str | Unset = UNSET
    difficulty: float | Unset = UNSET
    chainwork: str | Unset = UNSET
    previousblockhash: str | Unset = UNSET
    nextblockhash: str | Unset = UNSET
    confirmations: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        height = self.height

        time = self.time

        mediantime = self.mediantime

        tx_count = self.tx_count

        size = self.size

        strippedsize = self.strippedsize

        weight = self.weight

        version = self.version

        merkleroot = self.merkleroot

        nonce = self.nonce

        bits = self.bits

        difficulty = self.difficulty

        chainwork = self.chainwork

        previousblockhash = self.previousblockhash

        nextblockhash = self.nextblockhash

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
        hash_ = d.pop("hash", UNSET)

        height = d.pop("height", UNSET)

        time = d.pop("time", UNSET)

        mediantime = d.pop("mediantime", UNSET)

        tx_count = d.pop("txCount", UNSET)

        size = d.pop("size", UNSET)

        strippedsize = d.pop("strippedsize", UNSET)

        weight = d.pop("weight", UNSET)

        version = d.pop("version", UNSET)

        merkleroot = d.pop("merkleroot", UNSET)

        nonce = d.pop("nonce", UNSET)

        bits = d.pop("bits", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        chainwork = d.pop("chainwork", UNSET)

        previousblockhash = d.pop("previousblockhash", UNSET)

        nextblockhash = d.pop("nextblockhash", UNSET)

        confirmations = d.pop("confirmations", UNSET)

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
