from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rune_balance_dto import RuneBalanceDto


T = TypeVar("T", bound="AddressOrdinalsDto")


@_attrs_define
class AddressOrdinalsDto:
    """
    Attributes:
        address (None | str | Unset):
        inscriptions (list[str] | None | Unset):
        outputs (list[str] | None | Unset):
        runes_balances (list[RuneBalanceDto] | None | Unset):
        sat_balance (int | None | Unset):
        source (None | str | Unset):
    """

    address: None | str | Unset = UNSET
    inscriptions: list[str] | None | Unset = UNSET
    outputs: list[str] | None | Unset = UNSET
    runes_balances: list[RuneBalanceDto] | None | Unset = UNSET
    sat_balance: int | None | Unset = UNSET
    source: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        inscriptions: list[str] | None | Unset
        if isinstance(self.inscriptions, Unset):
            inscriptions = UNSET
        elif isinstance(self.inscriptions, list):
            inscriptions = self.inscriptions

        else:
            inscriptions = self.inscriptions

        outputs: list[str] | None | Unset
        if isinstance(self.outputs, Unset):
            outputs = UNSET
        elif isinstance(self.outputs, list):
            outputs = self.outputs

        else:
            outputs = self.outputs

        runes_balances: list[dict[str, Any]] | None | Unset
        if isinstance(self.runes_balances, Unset):
            runes_balances = UNSET
        elif isinstance(self.runes_balances, list):
            runes_balances = []
            for runes_balances_type_0_item_data in self.runes_balances:
                runes_balances_type_0_item = runes_balances_type_0_item_data.to_dict()
                runes_balances.append(runes_balances_type_0_item)

        else:
            runes_balances = self.runes_balances

        sat_balance: int | None | Unset
        if isinstance(self.sat_balance, Unset):
            sat_balance = UNSET
        else:
            sat_balance = self.sat_balance

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if inscriptions is not UNSET:
            field_dict["inscriptions"] = inscriptions
        if outputs is not UNSET:
            field_dict["outputs"] = outputs
        if runes_balances is not UNSET:
            field_dict["runesBalances"] = runes_balances
        if sat_balance is not UNSET:
            field_dict["satBalance"] = sat_balance
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rune_balance_dto import RuneBalanceDto

        d = dict(src_dict)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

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

        def _parse_outputs(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                outputs_type_0 = cast(list[str], data)

                return outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        outputs = _parse_outputs(d.pop("outputs", UNSET))

        def _parse_runes_balances(data: object) -> list[RuneBalanceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                runes_balances_type_0 = []
                _runes_balances_type_0 = data
                for runes_balances_type_0_item_data in _runes_balances_type_0:
                    runes_balances_type_0_item = RuneBalanceDto.from_dict(runes_balances_type_0_item_data)

                    runes_balances_type_0.append(runes_balances_type_0_item)

                return runes_balances_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RuneBalanceDto] | None | Unset, data)

        runes_balances = _parse_runes_balances(d.pop("runesBalances", UNSET))

        def _parse_sat_balance(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sat_balance = _parse_sat_balance(d.pop("satBalance", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        address_ordinals_dto = cls(
            address=address,
            inscriptions=inscriptions,
            outputs=outputs,
            runes_balances=runes_balances,
            sat_balance=sat_balance,
            source=source,
        )

        address_ordinals_dto.additional_properties = d
        return address_ordinals_dto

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
