from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GovVoteDto")


@_attrs_define
class GovVoteDto:
    """
    Attributes:
        voter_role (str | Unset):
        voter_hash (str | Unset):
        drep_id (str | Unset):
        vote (str | Unset):
        tx_hash (str | Unset):
        voted_at (int | Unset):
        rationale_url (str | Unset):
        rationale_hash (str | Unset):
        has_script (bool | Unset):
        voter_id (str | Unset):
        committee_cold_hash (str | Unset):
    """

    voter_role: str | Unset = UNSET
    voter_hash: str | Unset = UNSET
    drep_id: str | Unset = UNSET
    vote: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    voted_at: int | Unset = UNSET
    rationale_url: str | Unset = UNSET
    rationale_hash: str | Unset = UNSET
    has_script: bool | Unset = UNSET
    voter_id: str | Unset = UNSET
    committee_cold_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        voter_role = self.voter_role

        voter_hash = self.voter_hash

        drep_id = self.drep_id

        vote = self.vote

        tx_hash = self.tx_hash

        voted_at = self.voted_at

        rationale_url = self.rationale_url

        rationale_hash = self.rationale_hash

        has_script = self.has_script

        voter_id = self.voter_id

        committee_cold_hash = self.committee_cold_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if voter_role is not UNSET:
            field_dict["voterRole"] = voter_role
        if voter_hash is not UNSET:
            field_dict["voterHash"] = voter_hash
        if drep_id is not UNSET:
            field_dict["drepId"] = drep_id
        if vote is not UNSET:
            field_dict["vote"] = vote
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if voted_at is not UNSET:
            field_dict["votedAt"] = voted_at
        if rationale_url is not UNSET:
            field_dict["rationaleUrl"] = rationale_url
        if rationale_hash is not UNSET:
            field_dict["rationaleHash"] = rationale_hash
        if has_script is not UNSET:
            field_dict["hasScript"] = has_script
        if voter_id is not UNSET:
            field_dict["voterId"] = voter_id
        if committee_cold_hash is not UNSET:
            field_dict["committeeColdHash"] = committee_cold_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        voter_role = d.pop("voterRole", UNSET)

        voter_hash = d.pop("voterHash", UNSET)

        drep_id = d.pop("drepId", UNSET)

        vote = d.pop("vote", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        voted_at = d.pop("votedAt", UNSET)

        rationale_url = d.pop("rationaleUrl", UNSET)

        rationale_hash = d.pop("rationaleHash", UNSET)

        has_script = d.pop("hasScript", UNSET)

        voter_id = d.pop("voterId", UNSET)

        committee_cold_hash = d.pop("committeeColdHash", UNSET)

        gov_vote_dto = cls(
            voter_role=voter_role,
            voter_hash=voter_hash,
            drep_id=drep_id,
            vote=vote,
            tx_hash=tx_hash,
            voted_at=voted_at,
            rationale_url=rationale_url,
            rationale_hash=rationale_hash,
            has_script=has_script,
            voter_id=voter_id,
            committee_cold_hash=committee_cold_hash,
        )

        gov_vote_dto.additional_properties = d
        return gov_vote_dto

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
