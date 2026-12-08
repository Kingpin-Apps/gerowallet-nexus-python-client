from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DRepVoteDto")


@_attrs_define
class DRepVoteDto:
    """
    Attributes:
        gov_action_id (None | str | Unset):
        gov_action_id_cip_129 (None | str | Unset):
        vote (None | str | Unset):
        block_time (int | None | Unset):
        vote_tx_hash (None | str | Unset):
        title (None | str | Unset):
        proposal_type (None | str | Unset):
    """

    gov_action_id: None | str | Unset = UNSET
    gov_action_id_cip_129: None | str | Unset = UNSET
    vote: None | str | Unset = UNSET
    block_time: int | None | Unset = UNSET
    vote_tx_hash: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    proposal_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gov_action_id: None | str | Unset
        if isinstance(self.gov_action_id, Unset):
            gov_action_id = UNSET
        else:
            gov_action_id = self.gov_action_id

        gov_action_id_cip_129: None | str | Unset
        if isinstance(self.gov_action_id_cip_129, Unset):
            gov_action_id_cip_129 = UNSET
        else:
            gov_action_id_cip_129 = self.gov_action_id_cip_129

        vote: None | str | Unset
        if isinstance(self.vote, Unset):
            vote = UNSET
        else:
            vote = self.vote

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        vote_tx_hash: None | str | Unset
        if isinstance(self.vote_tx_hash, Unset):
            vote_tx_hash = UNSET
        else:
            vote_tx_hash = self.vote_tx_hash

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        proposal_type: None | str | Unset
        if isinstance(self.proposal_type, Unset):
            proposal_type = UNSET
        else:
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

        def _parse_gov_action_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gov_action_id = _parse_gov_action_id(d.pop("govActionId", UNSET))

        def _parse_gov_action_id_cip_129(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gov_action_id_cip_129 = _parse_gov_action_id_cip_129(d.pop("govActionIdCip129", UNSET))

        def _parse_vote(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vote = _parse_vote(d.pop("vote", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_vote_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vote_tx_hash = _parse_vote_tx_hash(d.pop("voteTxHash", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_proposal_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        proposal_type = _parse_proposal_type(d.pop("proposalType", UNSET))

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
