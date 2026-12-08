from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        version (int | Unset):
        offer_id (str | Unset):
        offer_bech_32 (str | Unset):
        computed (OfferComputed | Unset):
    """

    version: int | Unset = UNSET
    offer_id: str | Unset = UNSET
    offer_bech_32: str | Unset = UNSET
    computed: OfferComputed | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        offer_id = self.offer_id

        offer_bech_32 = self.offer_bech_32

        computed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.computed, Unset):
            computed = self.computed.to_dict()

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
        version = d.pop("version", UNSET)

        offer_id = d.pop("offerId", UNSET)

        offer_bech_32 = d.pop("offerBech32", UNSET)

        _computed = d.pop("computed", UNSET)
        computed: OfferComputed | Unset
        if isinstance(_computed, Unset):
            computed = UNSET
        else:
            computed = OfferComputed.from_dict(_computed)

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
