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
        txid (None | str | Unset): Funding txid
        vout (int | None | Unset): Output index in the funding tx
        value (int | None | Unset): Value in satoshis
        status (None | Status | Unset): Status (confirmed flag, block height, block hash, block time)
        ordinals_indexed (bool | None | Unset): Only with includeOrdinals=true: true when ord's inscription/rune indices
            have processed this output, so inscriptions/runes below are authoritative (empty list = provably none). false
            when ord has not examined it (unconfirmed outputs, or ord lagging the chain tip); inscriptions/runes are then
            omitted, NOT empty.
        script_pubkey (None | str | Unset): Hex scriptPubKey (only with includeOrdinals=true)
        inscriptions (list[str] | None | Unset): Inscription IDs on this output (only with includeOrdinals=true; empty
            list = none)
        runes (list[RuneBalanceDto] | None | Unset): Rune balances on this output incl. runeId block:tx (only with
            includeOrdinals=true; empty list = none)
    """

    txid: None | str | Unset = UNSET
    vout: int | None | Unset = UNSET
    value: int | None | Unset = UNSET
    status: None | Status | Unset = UNSET
    ordinals_indexed: bool | None | Unset = UNSET
    script_pubkey: None | str | Unset = UNSET
    inscriptions: list[str] | None | Unset = UNSET
    runes: list[RuneBalanceDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.status import Status

        txid: None | str | Unset
        if isinstance(self.txid, Unset):
            txid = UNSET
        else:
            txid = self.txid

        vout: int | None | Unset
        if isinstance(self.vout, Unset):
            vout = UNSET
        else:
            vout = self.vout

        value: int | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        status: dict[str, Any] | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, Status):
            status = self.status.to_dict()
        else:
            status = self.status

        ordinals_indexed: bool | None | Unset
        if isinstance(self.ordinals_indexed, Unset):
            ordinals_indexed = UNSET
        else:
            ordinals_indexed = self.ordinals_indexed

        script_pubkey: None | str | Unset
        if isinstance(self.script_pubkey, Unset):
            script_pubkey = UNSET
        else:
            script_pubkey = self.script_pubkey

        inscriptions: list[str] | None | Unset
        if isinstance(self.inscriptions, Unset):
            inscriptions = UNSET
        elif isinstance(self.inscriptions, list):
            inscriptions = self.inscriptions

        else:
            inscriptions = self.inscriptions

        runes: list[dict[str, Any]] | None | Unset
        if isinstance(self.runes, Unset):
            runes = UNSET
        elif isinstance(self.runes, list):
            runes = []
            for runes_type_0_item_data in self.runes:
                runes_type_0_item = runes_type_0_item_data.to_dict()
                runes.append(runes_type_0_item)

        else:
            runes = self.runes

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

        def _parse_txid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        txid = _parse_txid(d.pop("txid", UNSET))

        def _parse_vout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vout = _parse_vout(d.pop("vout", UNSET))

        def _parse_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_status(data: object) -> None | Status | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                status_type_0 = Status.from_dict(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Status | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_ordinals_indexed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ordinals_indexed = _parse_ordinals_indexed(d.pop("ordinalsIndexed", UNSET))

        def _parse_script_pubkey(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_pubkey = _parse_script_pubkey(d.pop("scriptPubkey", UNSET))

        def _parse_inscriptions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inscriptions_type_0 = cast(list[str], data)

                return inscriptions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        inscriptions = _parse_inscriptions(d.pop("inscriptions", UNSET))

        def _parse_runes(data: object) -> list[RuneBalanceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                runes_type_0 = []
                _runes_type_0 = data
                for runes_type_0_item_data in _runes_type_0:
                    runes_type_0_item = RuneBalanceDto.from_dict(runes_type_0_item_data)

                    runes_type_0.append(runes_type_0_item)

                return runes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RuneBalanceDto] | None | Unset, data)

        runes = _parse_runes(d.pop("runes", UNSET))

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
