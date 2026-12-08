from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.offer_computed import OfferComputed


T = TypeVar("T", bound="OffchainOfferPayload")


@_attrs_define
class OffchainOfferPayload:
    """
    Attributes:
        version (int | None | Unset):
        offer_id (None | str | Unset):
        offer_bech_32 (None | str | Unset):
        computed (None | OfferComputed | Unset):
    """

    version: int | None | Unset = UNSET
    offer_id: None | str | Unset = UNSET
    offer_bech_32: None | str | Unset = UNSET
    computed: None | OfferComputed | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.offer_computed import OfferComputed

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        offer_id: None | str | Unset
        if isinstance(self.offer_id, Unset):
            offer_id = UNSET
        else:
            offer_id = self.offer_id

        offer_bech_32: None | str | Unset
        if isinstance(self.offer_bech_32, Unset):
            offer_bech_32 = UNSET
        else:
            offer_bech_32 = self.offer_bech_32

        computed: dict[str, Any] | None | Unset
        if isinstance(self.computed, Unset):
            computed = UNSET
        elif isinstance(self.computed, OfferComputed):
            computed = self.computed.to_dict()
        else:
            computed = self.computed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if offer_id is not UNSET:
            field_dict["offerId"] = offer_id
        if offer_bech_32 is not UNSET:
            field_dict["offerBech32"] = offer_bech_32
        if computed is not UNSET:
            field_dict["computed"] = computed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.offer_computed import OfferComputed

        d = dict(src_dict)

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_offer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_id = _parse_offer_id(d.pop("offerId", UNSET))

        def _parse_offer_bech_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_bech_32 = _parse_offer_bech_32(d.pop("offerBech32", UNSET))

        def _parse_computed(data: object) -> None | OfferComputed | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                computed_type_0 = OfferComputed.from_dict(data)

                return computed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OfferComputed | Unset, data)

        computed = _parse_computed(d.pop("computed", UNSET))

        offchain_offer_payload = cls(
            version=version,
            offer_id=offer_id,
            offer_bech_32=offer_bech_32,
            computed=computed,
        )

        offchain_offer_payload.additional_properties = d
        return offchain_offer_payload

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
