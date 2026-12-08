from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rune_balance_dto import RuneBalanceDto


T = TypeVar("T", bound="OutputDto")


@_attrs_define
class OutputDto:
    """
    Attributes:
        outpoint (None | str | Unset):
        address (None | str | Unset):
        value (int | None | Unset):
        script_pubkey (None | str | Unset):
        spent (bool | None | Unset):
        transaction (None | str | Unset):
        indexed (bool | None | Unset):
        confirmations (int | None | Unset):
        inscriptions (list[str] | None | Unset):
        runes (list[RuneBalanceDto] | None | Unset):
    """

    outpoint: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    value: int | None | Unset = UNSET
    script_pubkey: None | str | Unset = UNSET
    spent: bool | None | Unset = UNSET
    transaction: None | str | Unset = UNSET
    indexed: bool | None | Unset = UNSET
    confirmations: int | None | Unset = UNSET
    inscriptions: list[str] | None | Unset = UNSET
    runes: list[RuneBalanceDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outpoint: None | str | Unset
        if isinstance(self.outpoint, Unset):
            outpoint = UNSET
        else:
            outpoint = self.outpoint

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        value: int | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        script_pubkey: None | str | Unset
        if isinstance(self.script_pubkey, Unset):
            script_pubkey = UNSET
        else:
            script_pubkey = self.script_pubkey

        spent: bool | None | Unset
        if isinstance(self.spent, Unset):
            spent = UNSET
        else:
            spent = self.spent

        transaction: None | str | Unset
        if isinstance(self.transaction, Unset):
            transaction = UNSET
        else:
            transaction = self.transaction

        indexed: bool | None | Unset
        if isinstance(self.indexed, Unset):
            indexed = UNSET
        else:
            indexed = self.indexed

        confirmations: int | None | Unset
        if isinstance(self.confirmations, Unset):
            confirmations = UNSET
        else:
            confirmations = self.confirmations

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
        if outpoint is not UNSET:
            field_dict["outpoint"] = outpoint
        if address is not UNSET:
            field_dict["address"] = address
        if value is not UNSET:
            field_dict["value"] = value
        if script_pubkey is not UNSET:
            field_dict["scriptPubkey"] = script_pubkey
        if spent is not UNSET:
            field_dict["spent"] = spent
        if transaction is not UNSET:
            field_dict["transaction"] = transaction
        if indexed is not UNSET:
            field_dict["indexed"] = indexed
        if confirmations is not UNSET:
            field_dict["confirmations"] = confirmations
        if inscriptions is not UNSET:
            field_dict["inscriptions"] = inscriptions
        if runes is not UNSET:
            field_dict["runes"] = runes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rune_balance_dto import RuneBalanceDto

        d = dict(src_dict)

        def _parse_outpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outpoint = _parse_outpoint(d.pop("outpoint", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_script_pubkey(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_pubkey = _parse_script_pubkey(d.pop("scriptPubkey", UNSET))

        def _parse_spent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        spent = _parse_spent(d.pop("spent", UNSET))

        def _parse_transaction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transaction = _parse_transaction(d.pop("transaction", UNSET))

        def _parse_indexed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        indexed = _parse_indexed(d.pop("indexed", UNSET))

        def _parse_confirmations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        confirmations = _parse_confirmations(d.pop("confirmations", UNSET))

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

        output_dto = cls(
            outpoint=outpoint,
            address=address,
            value=value,
            script_pubkey=script_pubkey,
            spent=spent,
            transaction=transaction,
            indexed=indexed,
            confirmations=confirmations,
            inscriptions=inscriptions,
            runes=runes,
        )

        output_dto.additional_properties = d
        return output_dto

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
