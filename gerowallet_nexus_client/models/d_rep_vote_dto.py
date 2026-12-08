from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DRepVoteDto")


@_attrs_define
class DRepVoteDto:
    """
    Attributes:
        gov_action_id (str | Unset):
        gov_action_id_cip_129 (str | Unset):
        vote (str | Unset):
        block_time (int | Unset):
        vote_tx_hash (str | Unset):
        title (str | Unset):
        proposal_type (str | Unset):
    """

    gov_action_id: str | Unset = UNSET
    gov_action_id_cip_129: str | Unset = UNSET
    vote: str | Unset = UNSET
    block_time: int | Unset = UNSET
    vote_tx_hash: str | Unset = UNSET
    title: str | Unset = UNSET
    proposal_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gov_action_id = self.gov_action_id

        gov_action_id_cip_129 = self.gov_action_id_cip_129

        vote = self.vote

        block_time = self.block_time

        vote_tx_hash = self.vote_tx_hash

        title = self.title

        proposal_type = self.proposal_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gov_action_id is not UNSET:
            field_dict["govActionId"] = gov_action_id
        if gov_action_id_cip_129 is not UNSET:
            field_dict["govActionIdCip129"] = gov_action_id_cip_129
        if vote is not UNSET:
            field_dict["vote"] = vote
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if vote_tx_hash is not UNSET:
            field_dict["voteTxHash"] = vote_tx_hash
        if title is not UNSET:
            field_dict["title"] = title
        if proposal_type is not UNSET:
            field_dict["proposalType"] = proposal_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gov_action_id = d.pop("govActionId", UNSET)

        gov_action_id_cip_129 = d.pop("govActionIdCip129", UNSET)

        vote = d.pop("vote", UNSET)

        block_time = d.pop("blockTime", UNSET)

        vote_tx_hash = d.pop("voteTxHash", UNSET)

        title = d.pop("title", UNSET)

        proposal_type = d.pop("proposalType", UNSET)

        d_rep_vote_dto = cls(
            gov_action_id=gov_action_id,
            gov_action_id_cip_129=gov_action_id_cip_129,
            vote=vote,
            block_time=block_time,
            vote_tx_hash=vote_tx_hash,
            title=title,
            proposal_type=proposal_type,
        )

        d_rep_vote_dto.additional_properties = d
        return d_rep_vote_dto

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
