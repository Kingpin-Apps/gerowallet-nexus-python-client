from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.offer_leg_dto import OfferLegDto


T = TypeVar("T", bound="PostOfferResponse")


@_attrs_define
class PostOfferResponse:
    """
    Attributes:
        offer_id (str | Unset):
        gives (list[OfferLegDto] | Unset):
        wants (list[OfferLegDto] | Unset):
        expires_at (str | Unset):
        status (str | Unset):
        published (bool | Unset):
    """

    offer_id: str | Unset = UNSET
    gives: list[OfferLegDto] | Unset = UNSET
    wants: list[OfferLegDto] | Unset = UNSET
    expires_at: str | Unset = UNSET
    status: str | Unset = UNSET
    published: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offer_id = self.offer_id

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

        status = self.status

        published = self.published

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if offer_id is not UNSET:
            field_dict["offerId"] = offer_id
        if gives is not UNSET:
            field_dict["gives"] = gives
        if wants is not UNSET:
            field_dict["wants"] = wants
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if status is not UNSET:
            field_dict["status"] = status
        if published is not UNSET:
            field_dict["published"] = published

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.offer_leg_dto import OfferLegDto

        d = dict(src_dict)
        offer_id = d.pop("offerId", UNSET)

        _gives = d.pop("gives", UNSET)
        gives: list[OfferLegDto] | Unset = UNSET
        if _gives is not UNSET:
            gives = []
            for gives_item_data in _gives:
                gives_item = OfferLegDto.from_dict(gives_item_data)

                gives.append(gives_item)

        _wants = d.pop("wants", UNSET)
        wants: list[OfferLegDto] | Unset = UNSET
        if _wants is not UNSET:
            wants = []
            for wants_item_data in _wants:
                wants_item = OfferLegDto.from_dict(wants_item_data)

                wants.append(wants_item)

        expires_at = d.pop("expiresAt", UNSET)

        status = d.pop("status", UNSET)

        published = d.pop("published", UNSET)

        post_offer_response = cls(
            offer_id=offer_id,
            gives=gives,
            wants=wants,
            expires_at=expires_at,
            status=status,
            published=published,
        )

        post_offer_response.additional_properties = d
        return post_offer_response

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
