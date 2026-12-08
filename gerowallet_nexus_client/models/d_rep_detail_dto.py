from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        drep_id (None | str | Unset):
        drep_id_cip_105 (None | str | Unset):
        drep_hash (None | str | Unset):
        drep_type (None | str | Unset):
        status (None | str | Unset):
        active (bool | None | Unset):
        voting_power (int | None | Unset):
        deposit (int | None | Unset):
        registration_slot (int | None | Unset):
        expires_epoch_no (int | None | Unset):
        meta_url (None | str | Unset):
        meta_hash (None | str | Unset):
        hash_valid (bool | None | Unset):
        given_name (None | str | Unset):
        image_url (None | str | Unset):
        bio (None | str | Unset):
        objectives (None | str | Unset):
        motivations (None | str | Unset):
        references (list[Reference] | None | Unset):
        raw_metadata (Any | None | Unset):
    """

    drep_id: None | str | Unset = UNSET
    drep_id_cip_105: None | str | Unset = UNSET
    drep_hash: None | str | Unset = UNSET
    drep_type: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    active: bool | None | Unset = UNSET
    voting_power: int | None | Unset = UNSET
    deposit: int | None | Unset = UNSET
    registration_slot: int | None | Unset = UNSET
    expires_epoch_no: int | None | Unset = UNSET
    meta_url: None | str | Unset = UNSET
    meta_hash: None | str | Unset = UNSET
    hash_valid: bool | None | Unset = UNSET
    given_name: None | str | Unset = UNSET
    image_url: None | str | Unset = UNSET
    bio: None | str | Unset = UNSET
    objectives: None | str | Unset = UNSET
    motivations: None | str | Unset = UNSET
    references: list[Reference] | None | Unset = UNSET
    raw_metadata: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_id: None | str | Unset
        if isinstance(self.drep_id, Unset):
            drep_id = UNSET
        else:
            drep_id = self.drep_id

        drep_id_cip_105: None | str | Unset
        if isinstance(self.drep_id_cip_105, Unset):
            drep_id_cip_105 = UNSET
        else:
            drep_id_cip_105 = self.drep_id_cip_105

        drep_hash: None | str | Unset
        if isinstance(self.drep_hash, Unset):
            drep_hash = UNSET
        else:
            drep_hash = self.drep_hash

        drep_type: None | str | Unset
        if isinstance(self.drep_type, Unset):
            drep_type = UNSET
        else:
            drep_type = self.drep_type

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        voting_power: int | None | Unset
        if isinstance(self.voting_power, Unset):
            voting_power = UNSET
        else:
            voting_power = self.voting_power

        deposit: int | None | Unset
        if isinstance(self.deposit, Unset):
            deposit = UNSET
        else:
            deposit = self.deposit

        registration_slot: int | None | Unset
        if isinstance(self.registration_slot, Unset):
            registration_slot = UNSET
        else:
            registration_slot = self.registration_slot

        expires_epoch_no: int | None | Unset
        if isinstance(self.expires_epoch_no, Unset):
            expires_epoch_no = UNSET
        else:
            expires_epoch_no = self.expires_epoch_no

        meta_url: None | str | Unset
        if isinstance(self.meta_url, Unset):
            meta_url = UNSET
        else:
            meta_url = self.meta_url

        meta_hash: None | str | Unset
        if isinstance(self.meta_hash, Unset):
            meta_hash = UNSET
        else:
            meta_hash = self.meta_hash

        hash_valid: bool | None | Unset
        if isinstance(self.hash_valid, Unset):
            hash_valid = UNSET
        else:
            hash_valid = self.hash_valid

        given_name: None | str | Unset
        if isinstance(self.given_name, Unset):
            given_name = UNSET
        else:
            given_name = self.given_name

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        bio: None | str | Unset
        if isinstance(self.bio, Unset):
            bio = UNSET
        else:
            bio = self.bio

        objectives: None | str | Unset
        if isinstance(self.objectives, Unset):
            objectives = UNSET
        else:
            objectives = self.objectives

        motivations: None | str | Unset
        if isinstance(self.motivations, Unset):
            motivations = UNSET
        else:
            motivations = self.motivations

        references: list[dict[str, Any]] | None | Unset
        if isinstance(self.references, Unset):
            references = UNSET
        elif isinstance(self.references, list):
            references = []
            for references_type_0_item_data in self.references:
                references_type_0_item = references_type_0_item_data.to_dict()
                references.append(references_type_0_item)

        else:
            references = self.references

        raw_metadata: Any | None | Unset
        if isinstance(self.raw_metadata, Unset):
            raw_metadata = UNSET
        else:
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

        def _parse_drep_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drep_id = _parse_drep_id(d.pop("drepId", UNSET))

        def _parse_drep_id_cip_105(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drep_id_cip_105 = _parse_drep_id_cip_105(d.pop("drepIdCip105", UNSET))

        def _parse_drep_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drep_hash = _parse_drep_hash(d.pop("drepHash", UNSET))

        def _parse_drep_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drep_type = _parse_drep_type(d.pop("drepType", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_voting_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        voting_power = _parse_voting_power(d.pop("votingPower", UNSET))

        def _parse_deposit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deposit = _parse_deposit(d.pop("deposit", UNSET))

        def _parse_registration_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        registration_slot = _parse_registration_slot(d.pop("registrationSlot", UNSET))

        def _parse_expires_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expires_epoch_no = _parse_expires_epoch_no(d.pop("expiresEpochNo", UNSET))

        def _parse_meta_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meta_url = _parse_meta_url(d.pop("metaUrl", UNSET))

        def _parse_meta_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        meta_hash = _parse_meta_hash(d.pop("metaHash", UNSET))

        def _parse_hash_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        hash_valid = _parse_hash_valid(d.pop("hashValid", UNSET))

        def _parse_given_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        given_name = _parse_given_name(d.pop("givenName", UNSET))

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))

        def _parse_bio(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bio = _parse_bio(d.pop("bio", UNSET))

        def _parse_objectives(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        objectives = _parse_objectives(d.pop("objectives", UNSET))

        def _parse_motivations(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        motivations = _parse_motivations(d.pop("motivations", UNSET))

        def _parse_references(data: object) -> list[Reference] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                references_type_0 = []
                _references_type_0 = data
                for references_type_0_item_data in _references_type_0:
                    references_type_0_item = Reference.from_dict(references_type_0_item_data)

                    references_type_0.append(references_type_0_item)

                return references_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Reference] | None | Unset, data)

        references = _parse_references(d.pop("references", UNSET))

        def _parse_raw_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        raw_metadata = _parse_raw_metadata(d.pop("rawMetadata", UNSET))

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
