from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rune_terms_dto import RuneTermsDto


T = TypeVar("T", bound="RuneDto")


@_attrs_define
class RuneDto:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        symbol (str | Unset):
        divisibility (int | Unset):
        block (int | Unset):
        etching (str | Unset):
        mints (int | Unset):
        number (int | Unset):
        premine (int | Unset):
        burned (int | Unset):
        timestamp (int | Unset):
        turbo (bool | Unset):
        mintable (bool | Unset):
        parent (str | Unset):
        terms (RuneTermsDto | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    divisibility: int | Unset = UNSET
    block: int | Unset = UNSET
    etching: str | Unset = UNSET
    mints: int | Unset = UNSET
    number: int | Unset = UNSET
    premine: int | Unset = UNSET
    burned: int | Unset = UNSET
    timestamp: int | Unset = UNSET
    turbo: bool | Unset = UNSET
    mintable: bool | Unset = UNSET
    parent: str | Unset = UNSET
    terms: RuneTermsDto | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        symbol = self.symbol

        divisibility = self.divisibility

        block = self.block

        etching = self.etching

        mints = self.mints

        number = self.number

        premine = self.premine

        burned = self.burned

        timestamp = self.timestamp

        turbo = self.turbo

        mintable = self.mintable

        parent = self.parent

        terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.terms, Unset):
            terms = self.terms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if divisibility is not UNSET:
            field_dict["divisibility"] = divisibility
        if block is not UNSET:
            field_dict["block"] = block
        if etching is not UNSET:
            field_dict["etching"] = etching
        if mints is not UNSET:
            field_dict["mints"] = mints
        if number is not UNSET:
            field_dict["number"] = number
        if premine is not UNSET:
            field_dict["premine"] = premine
        if burned is not UNSET:
            field_dict["burned"] = burned
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if turbo is not UNSET:
            field_dict["turbo"] = turbo
        if mintable is not UNSET:
            field_dict["mintable"] = mintable
        if parent is not UNSET:
            field_dict["parent"] = parent
        if terms is not UNSET:
            field_dict["terms"] = terms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rune_terms_dto import RuneTermsDto

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        divisibility = d.pop("divisibility", UNSET)

        block = d.pop("block", UNSET)

        etching = d.pop("etching", UNSET)

        mints = d.pop("mints", UNSET)

        number = d.pop("number", UNSET)

        premine = d.pop("premine", UNSET)

        burned = d.pop("burned", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        turbo = d.pop("turbo", UNSET)

        mintable = d.pop("mintable", UNSET)

        parent = d.pop("parent", UNSET)

        _terms = d.pop("terms", UNSET)
        terms: RuneTermsDto | Unset
        if isinstance(_terms, Unset):
            terms = UNSET
        else:
            terms = RuneTermsDto.from_dict(_terms)

        rune_dto = cls(
            id=id,
            name=name,
            symbol=symbol,
            divisibility=divisibility,
            block=block,
            etching=etching,
            mints=mints,
            number=number,
            premine=premine,
            burned=burned,
            timestamp=timestamp,
            turbo=turbo,
            mintable=mintable,
            parent=parent,
            terms=terms,
        )

        rune_dto.additional_properties = d
        return rune_dto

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
