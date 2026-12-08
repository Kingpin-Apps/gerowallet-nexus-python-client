from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GovVotingSummaryDto")


@_attrs_define
class GovVotingSummaryDto:
    """
    Attributes:
        epoch_no (int | Unset):
        yes_vote_power (int | Unset):
        no_vote_power (int | Unset):
        abstain_vote_power (int | Unset):
        yes_pct (float | Unset):
        no_pct (float | Unset):
        yes_votes_cast (int | Unset):
        no_votes_cast (int | Unset):
        abstain_votes_cast (int | Unset):
        always_no_confidence_vote_power (int | Unset):
        always_abstain_vote_power (int | Unset):
        cc_yes_votes (int | Unset):
        cc_no_votes (int | Unset):
        cc_abstain_votes (int | Unset):
        cc_threshold (int | Unset):
        cc_yes_pct (float | Unset):
        cc_no_pct (float | Unset):
        spo_yes_votes_cast (int | Unset):
        spo_no_votes_cast (int | Unset):
        spo_abstain_votes_cast (int | Unset):
        spo_yes_vote_power (int | Unset):
        spo_no_vote_power (int | Unset):
        spo_abstain_vote_power (int | Unset):
        spo_not_voted_power (int | Unset):
        spo_yes_pct (float | Unset):
        spo_no_pct (float | Unset):
        not_voted_power (int | Unset):
    """

    epoch_no: int | Unset = UNSET
    yes_vote_power: int | Unset = UNSET
    no_vote_power: int | Unset = UNSET
    abstain_vote_power: int | Unset = UNSET
    yes_pct: float | Unset = UNSET
    no_pct: float | Unset = UNSET
    yes_votes_cast: int | Unset = UNSET
    no_votes_cast: int | Unset = UNSET
    abstain_votes_cast: int | Unset = UNSET
    always_no_confidence_vote_power: int | Unset = UNSET
    always_abstain_vote_power: int | Unset = UNSET
    cc_yes_votes: int | Unset = UNSET
    cc_no_votes: int | Unset = UNSET
    cc_abstain_votes: int | Unset = UNSET
    cc_threshold: int | Unset = UNSET
    cc_yes_pct: float | Unset = UNSET
    cc_no_pct: float | Unset = UNSET
    spo_yes_votes_cast: int | Unset = UNSET
    spo_no_votes_cast: int | Unset = UNSET
    spo_abstain_votes_cast: int | Unset = UNSET
    spo_yes_vote_power: int | Unset = UNSET
    spo_no_vote_power: int | Unset = UNSET
    spo_abstain_vote_power: int | Unset = UNSET
    spo_not_voted_power: int | Unset = UNSET
    spo_yes_pct: float | Unset = UNSET
    spo_no_pct: float | Unset = UNSET
    not_voted_power: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch_no = self.epoch_no

        yes_vote_power = self.yes_vote_power

        no_vote_power = self.no_vote_power

        abstain_vote_power = self.abstain_vote_power

        yes_pct = self.yes_pct

        no_pct = self.no_pct

        yes_votes_cast = self.yes_votes_cast

        no_votes_cast = self.no_votes_cast

        abstain_votes_cast = self.abstain_votes_cast

        always_no_confidence_vote_power = self.always_no_confidence_vote_power

        always_abstain_vote_power = self.always_abstain_vote_power

        cc_yes_votes = self.cc_yes_votes

        cc_no_votes = self.cc_no_votes

        cc_abstain_votes = self.cc_abstain_votes

        cc_threshold = self.cc_threshold

        cc_yes_pct = self.cc_yes_pct

        cc_no_pct = self.cc_no_pct

        spo_yes_votes_cast = self.spo_yes_votes_cast

        spo_no_votes_cast = self.spo_no_votes_cast

        spo_abstain_votes_cast = self.spo_abstain_votes_cast

        spo_yes_vote_power = self.spo_yes_vote_power

        spo_no_vote_power = self.spo_no_vote_power

        spo_abstain_vote_power = self.spo_abstain_vote_power

        spo_not_voted_power = self.spo_not_voted_power

        spo_yes_pct = self.spo_yes_pct

        spo_no_pct = self.spo_no_pct

        not_voted_power = self.not_voted_power

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch_no is not UNSET:
            field_dict["epochNo"] = epoch_no
        if yes_vote_power is not UNSET:
            field_dict["yesVotePower"] = yes_vote_power
        if no_vote_power is not UNSET:
            field_dict["noVotePower"] = no_vote_power
        if abstain_vote_power is not UNSET:
            field_dict["abstainVotePower"] = abstain_vote_power
        if yes_pct is not UNSET:
            field_dict["yesPct"] = yes_pct
        if no_pct is not UNSET:
            field_dict["noPct"] = no_pct
        if yes_votes_cast is not UNSET:
            field_dict["yesVotesCast"] = yes_votes_cast
        if no_votes_cast is not UNSET:
            field_dict["noVotesCast"] = no_votes_cast
        if abstain_votes_cast is not UNSET:
            field_dict["abstainVotesCast"] = abstain_votes_cast
        if always_no_confidence_vote_power is not UNSET:
            field_dict["alwaysNoConfidenceVotePower"] = always_no_confidence_vote_power
        if always_abstain_vote_power is not UNSET:
            field_dict["alwaysAbstainVotePower"] = always_abstain_vote_power
        if cc_yes_votes is not UNSET:
            field_dict["ccYesVotes"] = cc_yes_votes
        if cc_no_votes is not UNSET:
            field_dict["ccNoVotes"] = cc_no_votes
        if cc_abstain_votes is not UNSET:
            field_dict["ccAbstainVotes"] = cc_abstain_votes
        if cc_threshold is not UNSET:
            field_dict["ccThreshold"] = cc_threshold
        if cc_yes_pct is not UNSET:
            field_dict["ccYesPct"] = cc_yes_pct
        if cc_no_pct is not UNSET:
            field_dict["ccNoPct"] = cc_no_pct
        if spo_yes_votes_cast is not UNSET:
            field_dict["spoYesVotesCast"] = spo_yes_votes_cast
        if spo_no_votes_cast is not UNSET:
            field_dict["spoNoVotesCast"] = spo_no_votes_cast
        if spo_abstain_votes_cast is not UNSET:
            field_dict["spoAbstainVotesCast"] = spo_abstain_votes_cast
        if spo_yes_vote_power is not UNSET:
            field_dict["spoYesVotePower"] = spo_yes_vote_power
        if spo_no_vote_power is not UNSET:
            field_dict["spoNoVotePower"] = spo_no_vote_power
        if spo_abstain_vote_power is not UNSET:
            field_dict["spoAbstainVotePower"] = spo_abstain_vote_power
        if spo_not_voted_power is not UNSET:
            field_dict["spoNotVotedPower"] = spo_not_voted_power
        if spo_yes_pct is not UNSET:
            field_dict["spoYesPct"] = spo_yes_pct
        if spo_no_pct is not UNSET:
            field_dict["spoNoPct"] = spo_no_pct
        if not_voted_power is not UNSET:
            field_dict["notVotedPower"] = not_voted_power

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch_no = d.pop("epochNo", UNSET)

        yes_vote_power = d.pop("yesVotePower", UNSET)

        no_vote_power = d.pop("noVotePower", UNSET)

        abstain_vote_power = d.pop("abstainVotePower", UNSET)

        yes_pct = d.pop("yesPct", UNSET)

        no_pct = d.pop("noPct", UNSET)

        yes_votes_cast = d.pop("yesVotesCast", UNSET)

        no_votes_cast = d.pop("noVotesCast", UNSET)

        abstain_votes_cast = d.pop("abstainVotesCast", UNSET)

        always_no_confidence_vote_power = d.pop("alwaysNoConfidenceVotePower", UNSET)

        always_abstain_vote_power = d.pop("alwaysAbstainVotePower", UNSET)

        cc_yes_votes = d.pop("ccYesVotes", UNSET)

        cc_no_votes = d.pop("ccNoVotes", UNSET)

        cc_abstain_votes = d.pop("ccAbstainVotes", UNSET)

        cc_threshold = d.pop("ccThreshold", UNSET)

        cc_yes_pct = d.pop("ccYesPct", UNSET)

        cc_no_pct = d.pop("ccNoPct", UNSET)

        spo_yes_votes_cast = d.pop("spoYesVotesCast", UNSET)

        spo_no_votes_cast = d.pop("spoNoVotesCast", UNSET)

        spo_abstain_votes_cast = d.pop("spoAbstainVotesCast", UNSET)

        spo_yes_vote_power = d.pop("spoYesVotePower", UNSET)

        spo_no_vote_power = d.pop("spoNoVotePower", UNSET)

        spo_abstain_vote_power = d.pop("spoAbstainVotePower", UNSET)

        spo_not_voted_power = d.pop("spoNotVotedPower", UNSET)

        spo_yes_pct = d.pop("spoYesPct", UNSET)

        spo_no_pct = d.pop("spoNoPct", UNSET)

        not_voted_power = d.pop("notVotedPower", UNSET)

        gov_voting_summary_dto = cls(
            epoch_no=epoch_no,
            yes_vote_power=yes_vote_power,
            no_vote_power=no_vote_power,
            abstain_vote_power=abstain_vote_power,
            yes_pct=yes_pct,
            no_pct=no_pct,
            yes_votes_cast=yes_votes_cast,
            no_votes_cast=no_votes_cast,
            abstain_votes_cast=abstain_votes_cast,
            always_no_confidence_vote_power=always_no_confidence_vote_power,
            always_abstain_vote_power=always_abstain_vote_power,
            cc_yes_votes=cc_yes_votes,
            cc_no_votes=cc_no_votes,
            cc_abstain_votes=cc_abstain_votes,
            cc_threshold=cc_threshold,
            cc_yes_pct=cc_yes_pct,
            cc_no_pct=cc_no_pct,
            spo_yes_votes_cast=spo_yes_votes_cast,
            spo_no_votes_cast=spo_no_votes_cast,
            spo_abstain_votes_cast=spo_abstain_votes_cast,
            spo_yes_vote_power=spo_yes_vote_power,
            spo_no_vote_power=spo_no_vote_power,
            spo_abstain_vote_power=spo_abstain_vote_power,
            spo_not_voted_power=spo_not_voted_power,
            spo_yes_pct=spo_yes_pct,
            spo_no_pct=spo_no_pct,
            not_voted_power=not_voted_power,
        )

        gov_voting_summary_dto.additional_properties = d
        return gov_voting_summary_dto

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
