from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.token_leg import TokenLeg


T = TypeVar("T", bound="OfferComputed")


@_attrs_define
class OfferComputed:
    """
    Attributes:
        gives (list[TokenLeg] | None | Unset):
        wants (list[TokenLeg] | None | Unset):
        expires_at (None | str | Unset):
        input_nullifiers (list[str] | None | Unset):
        first_seen_at (None | str | Unset):
        status (None | str | Unset):
    """

    gives: list[TokenLeg] | None | Unset = UNSET
    wants: list[TokenLeg] | None | Unset = UNSET
    expires_at: None | str | Unset = UNSET
    input_nullifiers: list[str] | None | Unset = UNSET
    first_seen_at: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gives: list[dict[str, Any]] | None | Unset
        if isinstance(self.gives, Unset):
            gives = UNSET
        elif isinstance(self.gives, list):
            gives = []
            for gives_type_0_item_data in self.gives:
                gives_type_0_item = gives_type_0_item_data.to_dict()
                gives.append(gives_type_0_item)

        else:
            gives = self.gives

        wants: list[dict[str, Any]] | None | Unset
        if isinstance(self.wants, Unset):
            wants = UNSET
        elif isinstance(self.wants, list):
            wants = []
            for wants_type_0_item_data in self.wants:
                wants_type_0_item = wants_type_0_item_data.to_dict()
                wants.append(wants_type_0_item)

        else:
            wants = self.wants

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        input_nullifiers: list[str] | None | Unset
        if isinstance(self.input_nullifiers, Unset):
            input_nullifiers = UNSET
        elif isinstance(self.input_nullifiers, list):
            input_nullifiers = self.input_nullifiers

        else:
            input_nullifiers = self.input_nullifiers

        first_seen_at: None | str | Unset
        if isinstance(self.first_seen_at, Unset):
            first_seen_at = UNSET
        else:
            first_seen_at = self.first_seen_at

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gives is not UNSET:
            field_dict["gives"] = gives
        if wants is not UNSET:
            field_dict["wants"] = wants
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if input_nullifiers is not UNSET:
            field_dict["inputNullifiers"] = input_nullifiers
        if first_seen_at is not UNSET:
            field_dict["firstSeenAt"] = first_seen_at
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_leg import TokenLeg

        d = dict(src_dict)

        def _parse_gives(data: object) -> list[TokenLeg] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                gives_type_0 = []
                _gives_type_0 = data
                for gives_type_0_item_data in _gives_type_0:
                    gives_type_0_item = TokenLeg.from_dict(gives_type_0_item_data)

                    gives_type_0.append(gives_type_0_item)

                return gives_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TokenLeg] | None | Unset, data)

        gives = _parse_gives(d.pop("gives", UNSET))

        def _parse_wants(data: object) -> list[TokenLeg] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                wants_type_0 = []
                _wants_type_0 = data
                for wants_type_0_item_data in _wants_type_0:
                    wants_type_0_item = TokenLeg.from_dict(wants_type_0_item_data)

                    wants_type_0.append(wants_type_0_item)

                return wants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TokenLeg] | None | Unset, data)

        wants = _parse_wants(d.pop("wants", UNSET))

        def _parse_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        def _parse_input_nullifiers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                input_nullifiers_type_0 = cast(list[str], data)

                return input_nullifiers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        input_nullifiers = _parse_input_nullifiers(d.pop("inputNullifiers", UNSET))

        def _parse_first_seen_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_seen_at = _parse_first_seen_at(d.pop("firstSeenAt", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        offer_computed = cls(
            gives=gives,
            wants=wants,
            expires_at=expires_at,
            input_nullifiers=input_nullifiers,
            first_seen_at=first_seen_at,
            status=status,
        )

        offer_computed.additional_properties = d
        return offer_computed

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
