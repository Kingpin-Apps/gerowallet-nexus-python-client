from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DRepDto")


@_attrs_define
class DRepDto:
    """
    Attributes:
        drep_id (str | Unset):
        drep_id_cip_105 (str | Unset):
        drep_type (str | Unset):
        status (str | Unset):
        voting_power (int | Unset):
        given_name (str | Unset): The DRep's name from its CIP-119 metadata. Null when the DRep published none, and null
            in this list when the published name is longer than 256 characters (CIP-119 allows 80). The DRep's detail
            endpoint returns it in full.
        image_url (str | Unset): The DRep's image from its CIP-119 metadata, as published: normally an https or ipfs
            URL. Null when the DRep has no image, and null in this list when the published value is longer than 2,048
            characters, which in practice is an image embedded as a data: URI. The DRep's detail endpoint returns the value
            in full.
    """

    drep_id: str | Unset = UNSET
    drep_id_cip_105: str | Unset = UNSET
    drep_type: str | Unset = UNSET
    status: str | Unset = UNSET
    voting_power: int | Unset = UNSET
    given_name: str | Unset = UNSET
    image_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_id = self.drep_id

        drep_id_cip_105 = self.drep_id_cip_105

        drep_type = self.drep_type

        status = self.status

        voting_power = self.voting_power

        given_name = self.given_name

        image_url = self.image_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if drep_id is not UNSET:
            field_dict["drepId"] = drep_id
        if drep_id_cip_105 is not UNSET:
            field_dict["drepIdCip105"] = drep_id_cip_105
        if drep_type is not UNSET:
            field_dict["drepType"] = drep_type
        if status is not UNSET:
            field_dict["status"] = status
        if voting_power is not UNSET:
            field_dict["votingPower"] = voting_power
        if given_name is not UNSET:
            field_dict["givenName"] = given_name
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        drep_id = d.pop("drepId", UNSET)

        drep_id_cip_105 = d.pop("drepIdCip105", UNSET)

        drep_type = d.pop("drepType", UNSET)

        status = d.pop("status", UNSET)

        voting_power = d.pop("votingPower", UNSET)

        given_name = d.pop("givenName", UNSET)

        image_url = d.pop("imageUrl", UNSET)

        d_rep_dto = cls(
            drep_id=drep_id,
            drep_id_cip_105=drep_id_cip_105,
            drep_type=drep_type,
            status=status,
            voting_power=voting_power,
            given_name=given_name,
            image_url=image_url,
        )

        d_rep_dto.additional_properties = d
        return d_rep_dto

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
