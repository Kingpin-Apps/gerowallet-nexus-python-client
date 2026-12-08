from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        offer_id (None | str | Unset):
        gives (list[OfferLegDto] | None | Unset):
        wants (list[OfferLegDto] | None | Unset):
        expires_at (None | str | Unset):
        status (None | str | Unset):
        published (bool | None | Unset):
    """

    offer_id: None | str | Unset = UNSET
    gives: list[OfferLegDto] | None | Unset = UNSET
    wants: list[OfferLegDto] | None | Unset = UNSET
    expires_at: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    published: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offer_id: None | str | Unset
        if isinstance(self.offer_id, Unset):
            offer_id = UNSET
        else:
            offer_id = self.offer_id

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        published: bool | None | Unset
        if isinstance(self.published, Unset):
            published = UNSET
        else:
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

        def _parse_offer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_id = _parse_offer_id(d.pop("offerId", UNSET))

        def _parse_gives(data: object) -> list[OfferLegDto] | None | Unset:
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
                    gives_type_0_item = OfferLegDto.from_dict(gives_type_0_item_data)

                    gives_type_0.append(gives_type_0_item)

                return gives_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OfferLegDto] | None | Unset, data)

        gives = _parse_gives(d.pop("gives", UNSET))

        def _parse_wants(data: object) -> list[OfferLegDto] | None | Unset:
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
                    wants_type_0_item = OfferLegDto.from_dict(wants_type_0_item_data)

                    wants_type_0.append(wants_type_0_item)

                return wants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OfferLegDto] | None | Unset, data)

        wants = _parse_wants(d.pop("wants", UNSET))

        def _parse_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_published(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        published = _parse_published(d.pop("published", UNSET))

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
