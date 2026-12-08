from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GovVoteDto")


@_attrs_define
class GovVoteDto:
    """
    Attributes:
        voter_role (None | str | Unset):
        voter_hash (None | str | Unset):
        drep_id (None | str | Unset):
        vote (None | str | Unset):
        tx_hash (None | str | Unset):
        voted_at (int | None | Unset):
        rationale_url (None | str | Unset):
        rationale_hash (None | str | Unset):
        has_script (bool | None | Unset):
        voter_id (None | str | Unset):
        committee_cold_hash (None | str | Unset):
    """

    voter_role: None | str | Unset = UNSET
    voter_hash: None | str | Unset = UNSET
    drep_id: None | str | Unset = UNSET
    vote: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    voted_at: int | None | Unset = UNSET
    rationale_url: None | str | Unset = UNSET
    rationale_hash: None | str | Unset = UNSET
    has_script: bool | None | Unset = UNSET
    voter_id: None | str | Unset = UNSET
    committee_cold_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        voter_role: None | str | Unset
        if isinstance(self.voter_role, Unset):
            voter_role = UNSET
        else:
            voter_role = self.voter_role

        voter_hash: None | str | Unset
        if isinstance(self.voter_hash, Unset):
            voter_hash = UNSET
        else:
            voter_hash = self.voter_hash

        drep_id: None | str | Unset
        if isinstance(self.drep_id, Unset):
            drep_id = UNSET
        else:
            drep_id = self.drep_id

        vote: None | str | Unset
        if isinstance(self.vote, Unset):
            vote = UNSET
        else:
            vote = self.vote

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        voted_at: int | None | Unset
        if isinstance(self.voted_at, Unset):
            voted_at = UNSET
        else:
            voted_at = self.voted_at

        rationale_url: None | str | Unset
        if isinstance(self.rationale_url, Unset):
            rationale_url = UNSET
        else:
            rationale_url = self.rationale_url

        rationale_hash: None | str | Unset
        if isinstance(self.rationale_hash, Unset):
            rationale_hash = UNSET
        else:
            rationale_hash = self.rationale_hash

        has_script: bool | None | Unset
        if isinstance(self.has_script, Unset):
            has_script = UNSET
        else:
            has_script = self.has_script

        voter_id: None | str | Unset
        if isinstance(self.voter_id, Unset):
            voter_id = UNSET
        else:
            voter_id = self.voter_id

        committee_cold_hash: None | str | Unset
        if isinstance(self.committee_cold_hash, Unset):
            committee_cold_hash = UNSET
        else:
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

        def _parse_voter_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voter_role = _parse_voter_role(d.pop("voterRole", UNSET))

        def _parse_voter_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voter_hash = _parse_voter_hash(d.pop("voterHash", UNSET))

        def _parse_drep_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drep_id = _parse_drep_id(d.pop("drepId", UNSET))

        def _parse_vote(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vote = _parse_vote(d.pop("vote", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_voted_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        voted_at = _parse_voted_at(d.pop("votedAt", UNSET))

        def _parse_rationale_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rationale_url = _parse_rationale_url(d.pop("rationaleUrl", UNSET))

        def _parse_rationale_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rationale_hash = _parse_rationale_hash(d.pop("rationaleHash", UNSET))

        def _parse_has_script(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_script = _parse_has_script(d.pop("hasScript", UNSET))

        def _parse_voter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voter_id = _parse_voter_id(d.pop("voterId", UNSET))

        def _parse_committee_cold_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        committee_cold_hash = _parse_committee_cold_hash(d.pop("committeeColdHash", UNSET))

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
