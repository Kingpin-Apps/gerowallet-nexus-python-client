from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reference import Reference


T = TypeVar("T", bound="GovProposalDetailDto")


@_attrs_define
class GovProposalDetailDto:
    """
    Attributes:
        gov_action_id (str | Unset):
        gov_action_id_cip_129 (str | Unset):
        tx_hash (str | Unset):
        index (int | Unset):
        slot (int | Unset):
        type_ (str | Unset):
        status (str | Unset):
        deposit (int | Unset):
        return_address (str | Unset):
        anchor_url (str | Unset):
        anchor_hash (str | Unset):
        gov_action (Any | Unset):
        raw_metadata (Any | Unset):
        title (str | Unset):
        abstract_text (str | Unset):
        motivation (str | Unset):
        rationale (str | Unset):
        references (list[Reference] | Unset):
        authors (list[str] | Unset):
        hash_valid (bool | Unset):
        submitted_epoch (int | Unset):
        expires_epoch (int | Unset):
    """

    gov_action_id: str | Unset = UNSET
    gov_action_id_cip_129: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    index: int | Unset = UNSET
    slot: int | Unset = UNSET
    type_: str | Unset = UNSET
    status: str | Unset = UNSET
    deposit: int | Unset = UNSET
    return_address: str | Unset = UNSET
    anchor_url: str | Unset = UNSET
    anchor_hash: str | Unset = UNSET
    gov_action: Any | Unset = UNSET
    raw_metadata: Any | Unset = UNSET
    title: str | Unset = UNSET
    abstract_text: str | Unset = UNSET
    motivation: str | Unset = UNSET
    rationale: str | Unset = UNSET
    references: list[Reference] | Unset = UNSET
    authors: list[str] | Unset = UNSET
    hash_valid: bool | Unset = UNSET
    submitted_epoch: int | Unset = UNSET
    expires_epoch: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gov_action_id = self.gov_action_id

        gov_action_id_cip_129 = self.gov_action_id_cip_129

        tx_hash = self.tx_hash

        index = self.index

        slot = self.slot

        type_ = self.type_

        status = self.status

        deposit = self.deposit

        return_address = self.return_address

        anchor_url = self.anchor_url

        anchor_hash = self.anchor_hash

        gov_action = self.gov_action

        raw_metadata = self.raw_metadata

        title = self.title

        abstract_text = self.abstract_text

        motivation = self.motivation

        rationale = self.rationale

        references: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        authors: list[str] | Unset = UNSET
        if not isinstance(self.authors, Unset):
            authors = self.authors

        hash_valid = self.hash_valid

        submitted_epoch = self.submitted_epoch

        expires_epoch = self.expires_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gov_action_id is not UNSET:
            field_dict["govActionId"] = gov_action_id
        if gov_action_id_cip_129 is not UNSET:
            field_dict["govActionIdCip129"] = gov_action_id_cip_129
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if index is not UNSET:
            field_dict["index"] = index
        if slot is not UNSET:
            field_dict["slot"] = slot
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if return_address is not UNSET:
            field_dict["returnAddress"] = return_address
        if anchor_url is not UNSET:
            field_dict["anchorUrl"] = anchor_url
        if anchor_hash is not UNSET:
            field_dict["anchorHash"] = anchor_hash
        if gov_action is not UNSET:
            field_dict["govAction"] = gov_action
        if raw_metadata is not UNSET:
            field_dict["rawMetadata"] = raw_metadata
        if title is not UNSET:
            field_dict["title"] = title
        if abstract_text is not UNSET:
            field_dict["abstractText"] = abstract_text
        if motivation is not UNSET:
            field_dict["motivation"] = motivation
        if rationale is not UNSET:
            field_dict["rationale"] = rationale
        if references is not UNSET:
            field_dict["references"] = references
        if authors is not UNSET:
            field_dict["authors"] = authors
        if hash_valid is not UNSET:
            field_dict["hashValid"] = hash_valid
        if submitted_epoch is not UNSET:
            field_dict["submittedEpoch"] = submitted_epoch
        if expires_epoch is not UNSET:
            field_dict["expiresEpoch"] = expires_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reference import Reference

        d = dict(src_dict)
        gov_action_id = d.pop("govActionId", UNSET)

        gov_action_id_cip_129 = d.pop("govActionIdCip129", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        index = d.pop("index", UNSET)

        slot = d.pop("slot", UNSET)

        type_ = d.pop("type", UNSET)

        status = d.pop("status", UNSET)

        deposit = d.pop("deposit", UNSET)

        return_address = d.pop("returnAddress", UNSET)

        anchor_url = d.pop("anchorUrl", UNSET)

        anchor_hash = d.pop("anchorHash", UNSET)

        gov_action = d.pop("govAction", UNSET)

        raw_metadata = d.pop("rawMetadata", UNSET)

        title = d.pop("title", UNSET)

        abstract_text = d.pop("abstractText", UNSET)

        motivation = d.pop("motivation", UNSET)

        rationale = d.pop("rationale", UNSET)

        _references = d.pop("references", UNSET)
        references: list[Reference] | Unset = UNSET
        if _references is not UNSET:
            references = []
            for references_item_data in _references:
                references_item = Reference.from_dict(references_item_data)

                references.append(references_item)

        authors = cast(list[str], d.pop("authors", UNSET))

        hash_valid = d.pop("hashValid", UNSET)

        submitted_epoch = d.pop("submittedEpoch", UNSET)

        expires_epoch = d.pop("expiresEpoch", UNSET)

        gov_proposal_detail_dto = cls(
            gov_action_id=gov_action_id,
            gov_action_id_cip_129=gov_action_id_cip_129,
            tx_hash=tx_hash,
            index=index,
            slot=slot,
            type_=type_,
            status=status,
            deposit=deposit,
            return_address=return_address,
            anchor_url=anchor_url,
            anchor_hash=anchor_hash,
            gov_action=gov_action,
            raw_metadata=raw_metadata,
            title=title,
            abstract_text=abstract_text,
            motivation=motivation,
            rationale=rationale,
            references=references,
            authors=authors,
            hash_valid=hash_valid,
            submitted_epoch=submitted_epoch,
            expires_epoch=expires_epoch,
        )

        gov_proposal_detail_dto.additional_properties = d
        return gov_proposal_detail_dto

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
