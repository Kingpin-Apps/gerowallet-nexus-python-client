from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        id (None | str | Unset):
        name (None | str | Unset):
        symbol (None | str | Unset):
        divisibility (int | None | Unset):
        block (int | None | Unset):
        etching (None | str | Unset):
        mints (int | None | Unset):
        number (int | None | Unset):
        premine (int | None | Unset):
        burned (int | None | Unset):
        timestamp (int | None | Unset):
        turbo (bool | None | Unset):
        mintable (bool | None | Unset):
        parent (None | str | Unset):
        terms (None | RuneTermsDto | Unset):
    """

    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    symbol: None | str | Unset = UNSET
    divisibility: int | None | Unset = UNSET
    block: int | None | Unset = UNSET
    etching: None | str | Unset = UNSET
    mints: int | None | Unset = UNSET
    number: int | None | Unset = UNSET
    premine: int | None | Unset = UNSET
    burned: int | None | Unset = UNSET
    timestamp: int | None | Unset = UNSET
    turbo: bool | None | Unset = UNSET
    mintable: bool | None | Unset = UNSET
    parent: None | str | Unset = UNSET
    terms: None | RuneTermsDto | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.rune_terms_dto import RuneTermsDto

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        divisibility: int | None | Unset
        if isinstance(self.divisibility, Unset):
            divisibility = UNSET
        else:
            divisibility = self.divisibility

        block: int | None | Unset
        if isinstance(self.block, Unset):
            block = UNSET
        else:
            block = self.block

        etching: None | str | Unset
        if isinstance(self.etching, Unset):
            etching = UNSET
        else:
            etching = self.etching

        mints: int | None | Unset
        if isinstance(self.mints, Unset):
            mints = UNSET
        else:
            mints = self.mints

        number: int | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        premine: int | None | Unset
        if isinstance(self.premine, Unset):
            premine = UNSET
        else:
            premine = self.premine

        burned: int | None | Unset
        if isinstance(self.burned, Unset):
            burned = UNSET
        else:
            burned = self.burned

        timestamp: int | None | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        turbo: bool | None | Unset
        if isinstance(self.turbo, Unset):
            turbo = UNSET
        else:
            turbo = self.turbo

        mintable: bool | None | Unset
        if isinstance(self.mintable, Unset):
            mintable = UNSET
        else:
            mintable = self.mintable

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        terms: dict[str, Any] | None | Unset
        if isinstance(self.terms, Unset):
            terms = UNSET
        elif isinstance(self.terms, RuneTermsDto):
            terms = self.terms.to_dict()
        else:
            terms = self.terms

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

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))

        def _parse_divisibility(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        divisibility = _parse_divisibility(d.pop("divisibility", UNSET))

        def _parse_block(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block = _parse_block(d.pop("block", UNSET))

        def _parse_etching(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        etching = _parse_etching(d.pop("etching", UNSET))

        def _parse_mints(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mints = _parse_mints(d.pop("mints", UNSET))

        def _parse_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_premine(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        premine = _parse_premine(d.pop("premine", UNSET))

        def _parse_burned(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        burned = _parse_burned(d.pop("burned", UNSET))

        def _parse_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_turbo(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        turbo = _parse_turbo(d.pop("turbo", UNSET))

        def _parse_mintable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mintable = _parse_mintable(d.pop("mintable", UNSET))

        def _parse_parent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent = _parse_parent(d.pop("parent", UNSET))

        def _parse_terms(data: object) -> None | RuneTermsDto | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                terms_type_0 = RuneTermsDto.from_dict(data)

                return terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RuneTermsDto | Unset, data)

        terms = _parse_terms(d.pop("terms", UNSET))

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
