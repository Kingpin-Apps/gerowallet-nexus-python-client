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
        gives (list[TokenLeg] | Unset):
        wants (list[TokenLeg] | Unset):
        expires_at (str | Unset):
        input_nullifiers (list[str] | Unset):
        first_seen_at (str | Unset):
        status (str | Unset):
    """

    gives: list[TokenLeg] | Unset = UNSET
    wants: list[TokenLeg] | Unset = UNSET
    expires_at: str | Unset = UNSET
    input_nullifiers: list[str] | Unset = UNSET
    first_seen_at: str | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gives: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gives, Unset):
            gives = []
            for gives_item_data in self.gives:
                gives_item = gives_item_data.to_dict()
                gives.append(gives_item)

        wants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.wants, Unset):
            wants = []
            for wants_item_data in self.wants:
                wants_item = wants_item_data.to_dict()
                wants.append(wants_item)

        expires_at = self.expires_at

        input_nullifiers: list[str] | Unset = UNSET
        if not isinstance(self.input_nullifiers, Unset):
            input_nullifiers = self.input_nullifiers

        first_seen_at = self.first_seen_at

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
        _gives = d.pop("gives", UNSET)
        gives: list[TokenLeg] | Unset = UNSET
        if _gives is not UNSET:
            gives = []
            for gives_item_data in _gives:
                gives_item = TokenLeg.from_dict(gives_item_data)

                gives.append(gives_item)

        _wants = d.pop("wants", UNSET)
        wants: list[TokenLeg] | Unset = UNSET
        if _wants is not UNSET:
            wants = []
            for wants_item_data in _wants:
                wants_item = TokenLeg.from_dict(wants_item_data)

                wants.append(wants_item)

        expires_at = d.pop("expiresAt", UNSET)

        input_nullifiers = cast(list[str], d.pop("inputNullifiers", UNSET))

        first_seen_at = d.pop("firstSeenAt", UNSET)

        status = d.pop("status", UNSET)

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
