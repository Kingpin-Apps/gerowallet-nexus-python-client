from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rune_balance_dto import RuneBalanceDto
    from ..models.status import Status


T = TypeVar("T", bound="BitcoinUtxoDto")


@_attrs_define
class BitcoinUtxoDto:
    """Bitcoin unspent transaction output

    Attributes:
        txid (str | Unset): Funding txid
        vout (int | Unset): Output index in the funding tx
        value (int | Unset): Value in satoshis
        status (Status | Unset): UTxO confirmation status
        ordinals_indexed (bool | Unset): Only with includeOrdinals=true: true when ord's inscription/rune indices have
            processed this output, so inscriptions/runes below are authoritative (empty list = provably none). false when
            ord has not examined it (unconfirmed outputs, or ord lagging the chain tip); inscriptions/runes are then
            omitted, NOT empty.
        script_pubkey (str | Unset): Hex scriptPubKey (only with includeOrdinals=true)
        inscriptions (list[str] | Unset): Inscription IDs on this output (only with includeOrdinals=true; empty list =
            none)
        runes (list[RuneBalanceDto] | Unset): Rune balances on this output incl. runeId block:tx (only with
            includeOrdinals=true; empty list = none)
    """

    txid: str | Unset = UNSET
    vout: int | Unset = UNSET
    value: int | Unset = UNSET
    status: Status | Unset = UNSET
    ordinals_indexed: bool | Unset = UNSET
    script_pubkey: str | Unset = UNSET
    inscriptions: list[str] | Unset = UNSET
    runes: list[RuneBalanceDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        vout = self.vout

        value = self.value

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()

        ordinals_indexed = self.ordinals_indexed

        script_pubkey = self.script_pubkey

        inscriptions: list[str] | Unset = UNSET
        if not isinstance(self.inscriptions, Unset):
            inscriptions = self.inscriptions

        runes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.runes, Unset):
            runes = []
            for runes_item_data in self.runes:
                runes_item = runes_item_data.to_dict()
                runes.append(runes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if txid is not UNSET:
            field_dict["txid"] = txid
        if vout is not UNSET:
            field_dict["vout"] = vout
        if value is not UNSET:
            field_dict["value"] = value
        if status is not UNSET:
            field_dict["status"] = status
        if ordinals_indexed is not UNSET:
            field_dict["ordinalsIndexed"] = ordinals_indexed
        if script_pubkey is not UNSET:
            field_dict["scriptPubkey"] = script_pubkey
        if inscriptions is not UNSET:
            field_dict["inscriptions"] = inscriptions
        if runes is not UNSET:
            field_dict["runes"] = runes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rune_balance_dto import RuneBalanceDto
        from ..models.status import Status

        d = dict(src_dict)
        txid = d.pop("txid", UNSET)

        vout = d.pop("vout", UNSET)

        value = d.pop("value", UNSET)

        _status = d.pop("status", UNSET)
        status: Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = Status.from_dict(_status)

        ordinals_indexed = d.pop("ordinalsIndexed", UNSET)

        script_pubkey = d.pop("scriptPubkey", UNSET)

        inscriptions = cast(list[str], d.pop("inscriptions", UNSET))

        _runes = d.pop("runes", UNSET)
        runes: list[RuneBalanceDto] | Unset = UNSET
        if _runes is not UNSET:
            runes = []
            for runes_item_data in _runes:
                runes_item = RuneBalanceDto.from_dict(runes_item_data)

                runes.append(runes_item)

        bitcoin_utxo_dto = cls(
            txid=txid,
            vout=vout,
            value=value,
            status=status,
            ordinals_indexed=ordinals_indexed,
            script_pubkey=script_pubkey,
            inscriptions=inscriptions,
            runes=runes,
        )

        bitcoin_utxo_dto.additional_properties = d
        return bitcoin_utxo_dto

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
