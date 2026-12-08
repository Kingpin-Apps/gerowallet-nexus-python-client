from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinTransactionDto")


@_attrs_define
class BitcoinTransactionDto:
    """Bitcoin transaction

    Attributes:
        txid (str | Unset): Transaction id (txid)
        hash_ (str | Unset): Witness transaction id
        version (int | Unset): Transaction version
        locktime (int | Unset): Locktime
        size (int | Unset): Size in bytes
        vsize (int | Unset): Virtual size (vsize) in vbytes
        weight (int | Unset): Weight (BIP141)
        blockhash (str | Unset): Block hash containing this tx
        blockheight (int | Unset): Block height
        blocktime (int | Unset): Block time (epoch seconds)
        confirmations (int | Unset): Number of confirmations
        fee (float | Unset): Transaction fee in BTC (Core-native denomination, NOT satoshis). Present for confirmed
            transactions; may be absent for mempool transactions (bitcoind omits it without block undo data).
        vin (Any | Unset):
        vout (Any | Unset):
        hex_ (str | Unset): Raw serialized tx hex; present only when requested with includeHex=true
    """

    txid: str | Unset = UNSET
    hash_: str | Unset = UNSET
    version: int | Unset = UNSET
    locktime: int | Unset = UNSET
    size: int | Unset = UNSET
    vsize: int | Unset = UNSET
    weight: int | Unset = UNSET
    blockhash: str | Unset = UNSET
    blockheight: int | Unset = UNSET
    blocktime: int | Unset = UNSET
    confirmations: int | Unset = UNSET
    fee: float | Unset = UNSET
    vin: Any | Unset = UNSET
    vout: Any | Unset = UNSET
    hex_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        hash_ = self.hash_

        version = self.version

        locktime = self.locktime

        size = self.size

        vsize = self.vsize

        weight = self.weight

        blockhash = self.blockhash

        blockheight = self.blockheight

        blocktime = self.blocktime

        confirmations = self.confirmations

        fee = self.fee

        vin = self.vin

        vout = self.vout

        hex_ = self.hex_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if txid is not UNSET:
            field_dict["txid"] = txid
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if version is not UNSET:
            field_dict["version"] = version
        if locktime is not UNSET:
            field_dict["locktime"] = locktime
        if size is not UNSET:
            field_dict["size"] = size
        if vsize is not UNSET:
            field_dict["vsize"] = vsize
        if weight is not UNSET:
            field_dict["weight"] = weight
        if blockhash is not UNSET:
            field_dict["blockhash"] = blockhash
        if blockheight is not UNSET:
            field_dict["blockheight"] = blockheight
        if blocktime is not UNSET:
            field_dict["blocktime"] = blocktime
        if confirmations is not UNSET:
            field_dict["confirmations"] = confirmations
        if fee is not UNSET:
            field_dict["fee"] = fee
        if vin is not UNSET:
            field_dict["vin"] = vin
        if vout is not UNSET:
            field_dict["vout"] = vout
        if hex_ is not UNSET:
            field_dict["hex"] = hex_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        txid = d.pop("txid", UNSET)

        hash_ = d.pop("hash", UNSET)

        version = d.pop("version", UNSET)

        locktime = d.pop("locktime", UNSET)

        size = d.pop("size", UNSET)

        vsize = d.pop("vsize", UNSET)

        weight = d.pop("weight", UNSET)

        blockhash = d.pop("blockhash", UNSET)

        blockheight = d.pop("blockheight", UNSET)

        blocktime = d.pop("blocktime", UNSET)

        confirmations = d.pop("confirmations", UNSET)

        fee = d.pop("fee", UNSET)

        vin = d.pop("vin", UNSET)

        vout = d.pop("vout", UNSET)

        hex_ = d.pop("hex", UNSET)

        bitcoin_transaction_dto = cls(
            txid=txid,
            hash_=hash_,
            version=version,
            locktime=locktime,
            size=size,
            vsize=vsize,
            weight=weight,
            blockhash=blockhash,
            blockheight=blockheight,
            blocktime=blocktime,
            confirmations=confirmations,
            fee=fee,
            vin=vin,
            vout=vout,
            hex_=hex_,
        )

        bitcoin_transaction_dto.additional_properties = d
        return bitcoin_transaction_dto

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
