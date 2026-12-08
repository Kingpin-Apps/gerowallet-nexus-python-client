from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reference import Reference


T = TypeVar("T", bound="DRepDetailDto")


@_attrs_define
class DRepDetailDto:
    """
    Attributes:
        drep_id (str | Unset):
        drep_id_cip_105 (str | Unset):
        drep_hash (str | Unset):
        drep_type (str | Unset):
        status (str | Unset):
        active (bool | Unset):
        voting_power (int | Unset):
        deposit (int | Unset):
        registration_slot (int | Unset):
        expires_epoch_no (int | Unset):
        meta_url (str | Unset):
        meta_hash (str | Unset):
        hash_valid (bool | Unset):
        given_name (str | Unset):
        image_url (str | Unset):
        bio (str | Unset):
        objectives (str | Unset):
        motivations (str | Unset):
        references (list[Reference] | Unset):
        raw_metadata (Any | Unset):
    """

    drep_id: str | Unset = UNSET
    drep_id_cip_105: str | Unset = UNSET
    drep_hash: str | Unset = UNSET
    drep_type: str | Unset = UNSET
    status: str | Unset = UNSET
    active: bool | Unset = UNSET
    voting_power: int | Unset = UNSET
    deposit: int | Unset = UNSET
    registration_slot: int | Unset = UNSET
    expires_epoch_no: int | Unset = UNSET
    meta_url: str | Unset = UNSET
    meta_hash: str | Unset = UNSET
    hash_valid: bool | Unset = UNSET
    given_name: str | Unset = UNSET
    image_url: str | Unset = UNSET
    bio: str | Unset = UNSET
    objectives: str | Unset = UNSET
    motivations: str | Unset = UNSET
    references: list[Reference] | Unset = UNSET
    raw_metadata: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_id = self.drep_id

        drep_id_cip_105 = self.drep_id_cip_105

        drep_hash = self.drep_hash

        drep_type = self.drep_type

        status = self.status

        active = self.active

        voting_power = self.voting_power

        deposit = self.deposit

        registration_slot = self.registration_slot

        expires_epoch_no = self.expires_epoch_no

        meta_url = self.meta_url

        meta_hash = self.meta_hash

        hash_valid = self.hash_valid

        given_name = self.given_name

        image_url = self.image_url

        bio = self.bio

        objectives = self.objectives

        motivations = self.motivations

        references: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        raw_metadata = self.raw_metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if drep_id is not UNSET:
            field_dict["drepId"] = drep_id
        if drep_id_cip_105 is not UNSET:
            field_dict["drepIdCip105"] = drep_id_cip_105
        if drep_hash is not UNSET:
            field_dict["drepHash"] = drep_hash
        if drep_type is not UNSET:
            field_dict["drepType"] = drep_type
        if status is not UNSET:
            field_dict["status"] = status
        if active is not UNSET:
            field_dict["active"] = active
        if voting_power is not UNSET:
            field_dict["votingPower"] = voting_power
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if registration_slot is not UNSET:
            field_dict["registrationSlot"] = registration_slot
        if expires_epoch_no is not UNSET:
            field_dict["expiresEpochNo"] = expires_epoch_no
        if meta_url is not UNSET:
            field_dict["metaUrl"] = meta_url
        if meta_hash is not UNSET:
            field_dict["metaHash"] = meta_hash
        if hash_valid is not UNSET:
            field_dict["hashValid"] = hash_valid
        if given_name is not UNSET:
            field_dict["givenName"] = given_name
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if bio is not UNSET:
            field_dict["bio"] = bio
        if objectives is not UNSET:
            field_dict["objectives"] = objectives
        if motivations is not UNSET:
            field_dict["motivations"] = motivations
        if references is not UNSET:
            field_dict["references"] = references
        if raw_metadata is not UNSET:
            field_dict["rawMetadata"] = raw_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reference import Reference

        d = dict(src_dict)
        drep_id = d.pop("drepId", UNSET)

        drep_id_cip_105 = d.pop("drepIdCip105", UNSET)

        drep_hash = d.pop("drepHash", UNSET)

        drep_type = d.pop("drepType", UNSET)

        status = d.pop("status", UNSET)

        active = d.pop("active", UNSET)

        voting_power = d.pop("votingPower", UNSET)

        deposit = d.pop("deposit", UNSET)

        registration_slot = d.pop("registrationSlot", UNSET)

        expires_epoch_no = d.pop("expiresEpochNo", UNSET)

        meta_url = d.pop("metaUrl", UNSET)

        meta_hash = d.pop("metaHash", UNSET)

        hash_valid = d.pop("hashValid", UNSET)

        given_name = d.pop("givenName", UNSET)

        image_url = d.pop("imageUrl", UNSET)

        bio = d.pop("bio", UNSET)

        objectives = d.pop("objectives", UNSET)

        motivations = d.pop("motivations", UNSET)

        _references = d.pop("references", UNSET)
        references: list[Reference] | Unset = UNSET
        if _references is not UNSET:
            references = []
            for references_item_data in _references:
                references_item = Reference.from_dict(references_item_data)

                references.append(references_item)

        raw_metadata = d.pop("rawMetadata", UNSET)

        d_rep_detail_dto = cls(
            drep_id=drep_id,
            drep_id_cip_105=drep_id_cip_105,
            drep_hash=drep_hash,
            drep_type=drep_type,
            status=status,
            active=active,
            voting_power=voting_power,
            deposit=deposit,
            registration_slot=registration_slot,
            expires_epoch_no=expires_epoch_no,
            meta_url=meta_url,
            meta_hash=meta_hash,
            hash_valid=hash_valid,
            given_name=given_name,
            image_url=image_url,
            bio=bio,
            objectives=objectives,
            motivations=motivations,
            references=references,
            raw_metadata=raw_metadata,
        )

        d_rep_detail_dto.additional_properties = d
        return d_rep_detail_dto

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
