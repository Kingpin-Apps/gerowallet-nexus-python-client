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
        outpoint (str | Unset):
        address (str | Unset):
        value (int | Unset):
        script_pubkey (str | Unset):
        spent (bool | Unset):
        transaction (str | Unset):
        indexed (bool | Unset):
        confirmations (int | Unset):
        inscriptions (list[str] | Unset):
        runes (list[RuneBalanceDto] | Unset):
    """

    outpoint: str | Unset = UNSET
    address: str | Unset = UNSET
    value: int | Unset = UNSET
    script_pubkey: str | Unset = UNSET
    spent: bool | Unset = UNSET
    transaction: str | Unset = UNSET
    indexed: bool | Unset = UNSET
    confirmations: int | Unset = UNSET
    inscriptions: list[str] | Unset = UNSET
    runes: list[RuneBalanceDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outpoint = self.outpoint

        address = self.address

        value = self.value

        script_pubkey = self.script_pubkey

        spent = self.spent

        transaction = self.transaction

        indexed = self.indexed

        confirmations = self.confirmations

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
        outpoint = d.pop("outpoint", UNSET)

        address = d.pop("address", UNSET)

        value = d.pop("value", UNSET)

        script_pubkey = d.pop("scriptPubkey", UNSET)

        spent = d.pop("spent", UNSET)

        transaction = d.pop("transaction", UNSET)

        indexed = d.pop("indexed", UNSET)

        confirmations = d.pop("confirmations", UNSET)

        inscriptions = cast(list[str], d.pop("inscriptions", UNSET))

        _runes = d.pop("runes", UNSET)
        runes: list[RuneBalanceDto] | Unset = UNSET
        if _runes is not UNSET:
            runes = []
            for runes_item_data in _runes:
                runes_item = RuneBalanceDto.from_dict(runes_item_data)

                runes.append(runes_item)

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
