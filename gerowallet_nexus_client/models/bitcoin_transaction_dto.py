from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BitcoinTransactionDto")


@_attrs_define
class BitcoinTransactionDto:
    """Bitcoin transaction

    Attributes:
        txid (None | str | Unset): Transaction id (txid)
        hash_ (None | str | Unset): Witness transaction id
        version (int | None | Unset): Transaction version
        locktime (int | None | Unset): Locktime
        size (int | None | Unset): Size in bytes
        vsize (int | None | Unset): Virtual size (vsize) in vbytes
        weight (int | None | Unset): Weight (BIP141)
        blockhash (None | str | Unset): Block hash containing this tx
        blockheight (int | None | Unset): Block height
        blocktime (int | None | Unset): Block time (epoch seconds)
        confirmations (int | None | Unset): Number of confirmations
        fee (float | None | Unset): Transaction fee in BTC (Core-native denomination, NOT satoshis). Present for
            confirmed transactions; may be absent for mempool transactions (bitcoind omits it without block undo data).
        vin (Any | None | Unset): Inputs, bitcoind getrawtransaction verbosity-2 shape passed through unmodified
            (txinwitness untouched). prevout (with scriptPubKey.address / .type) is present for confirmed transactions only;
            mempool transactions lack undo data and return inputs without prevout.
        vout (Any | None | Unset): Outputs, bitcoind verbosity-2 shape passed through unmodified. value is BTC-
            denominated (Core-native).
        hex_ (None | str | Unset): Raw serialized tx hex; present only when requested with includeHex=true
    """

    txid: None | str | Unset = UNSET
    hash_: None | str | Unset = UNSET
    version: int | None | Unset = UNSET
    locktime: int | None | Unset = UNSET
    size: int | None | Unset = UNSET
    vsize: int | None | Unset = UNSET
    weight: int | None | Unset = UNSET
    blockhash: None | str | Unset = UNSET
    blockheight: int | None | Unset = UNSET
    blocktime: int | None | Unset = UNSET
    confirmations: int | None | Unset = UNSET
    fee: float | None | Unset = UNSET
    vin: Any | None | Unset = UNSET
    vout: Any | None | Unset = UNSET
    hex_: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid: None | str | Unset
        if isinstance(self.txid, Unset):
            txid = UNSET
        else:
            txid = self.txid

        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        locktime: int | None | Unset
        if isinstance(self.locktime, Unset):
            locktime = UNSET
        else:
            locktime = self.locktime

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        vsize: int | None | Unset
        if isinstance(self.vsize, Unset):
            vsize = UNSET
        else:
            vsize = self.vsize

        weight: int | None | Unset
        if isinstance(self.weight, Unset):
            weight = UNSET
        else:
            weight = self.weight

        blockhash: None | str | Unset
        if isinstance(self.blockhash, Unset):
            blockhash = UNSET
        else:
            blockhash = self.blockhash

        blockheight: int | None | Unset
        if isinstance(self.blockheight, Unset):
            blockheight = UNSET
        else:
            blockheight = self.blockheight

        blocktime: int | None | Unset
        if isinstance(self.blocktime, Unset):
            blocktime = UNSET
        else:
            blocktime = self.blocktime

        confirmations: int | None | Unset
        if isinstance(self.confirmations, Unset):
            confirmations = UNSET
        else:
            confirmations = self.confirmations

        fee: float | None | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        else:
            fee = self.fee

        vin: Any | None | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        vout: Any | None | Unset
        if isinstance(self.vout, Unset):
            vout = UNSET
        else:
            vout = self.vout

        hex_: None | str | Unset
        if isinstance(self.hex_, Unset):
            hex_ = UNSET
        else:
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

        def _parse_txid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        txid = _parse_txid(d.pop("txid", UNSET))

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_locktime(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        locktime = _parse_locktime(d.pop("locktime", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_vsize(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vsize = _parse_vsize(d.pop("vsize", UNSET))

        def _parse_weight(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        weight = _parse_weight(d.pop("weight", UNSET))

        def _parse_blockhash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        blockhash = _parse_blockhash(d.pop("blockhash", UNSET))

        def _parse_blockheight(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        blockheight = _parse_blockheight(d.pop("blockheight", UNSET))

        def _parse_blocktime(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        blocktime = _parse_blocktime(d.pop("blocktime", UNSET))

        def _parse_confirmations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        confirmations = _parse_confirmations(d.pop("confirmations", UNSET))

        def _parse_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_vin(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        vin = _parse_vin(d.pop("vin", UNSET))

        def _parse_vout(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        vout = _parse_vout(d.pop("vout", UNSET))

        def _parse_hex_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hex_ = _parse_hex_(d.pop("hex", UNSET))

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
