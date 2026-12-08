from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GovVotingSummaryDto")


@_attrs_define
class GovVotingSummaryDto:
    """
    Attributes:
        epoch_no (int | None | Unset):
        yes_vote_power (int | None | Unset):
        no_vote_power (int | None | Unset):
        abstain_vote_power (int | None | Unset):
        yes_pct (float | None | Unset):
        no_pct (float | None | Unset):
        yes_votes_cast (int | None | Unset):
        no_votes_cast (int | None | Unset):
        abstain_votes_cast (int | None | Unset):
        always_no_confidence_vote_power (int | None | Unset):
        always_abstain_vote_power (int | None | Unset):
        cc_yes_votes (int | None | Unset):
        cc_no_votes (int | None | Unset):
        cc_abstain_votes (int | None | Unset):
        cc_threshold (int | None | Unset):
        cc_yes_pct (float | None | Unset):
        cc_no_pct (float | None | Unset):
        spo_yes_votes_cast (int | None | Unset):
        spo_no_votes_cast (int | None | Unset):
        spo_abstain_votes_cast (int | None | Unset):
        spo_yes_vote_power (int | None | Unset):
        spo_no_vote_power (int | None | Unset):
        spo_abstain_vote_power (int | None | Unset):
        spo_not_voted_power (int | None | Unset):
        spo_yes_pct (float | None | Unset):
        spo_no_pct (float | None | Unset):
        not_voted_power (int | None | Unset):
    """

    epoch_no: int | None | Unset = UNSET
    yes_vote_power: int | None | Unset = UNSET
    no_vote_power: int | None | Unset = UNSET
    abstain_vote_power: int | None | Unset = UNSET
    yes_pct: float | None | Unset = UNSET
    no_pct: float | None | Unset = UNSET
    yes_votes_cast: int | None | Unset = UNSET
    no_votes_cast: int | None | Unset = UNSET
    abstain_votes_cast: int | None | Unset = UNSET
    always_no_confidence_vote_power: int | None | Unset = UNSET
    always_abstain_vote_power: int | None | Unset = UNSET
    cc_yes_votes: int | None | Unset = UNSET
    cc_no_votes: int | None | Unset = UNSET
    cc_abstain_votes: int | None | Unset = UNSET
    cc_threshold: int | None | Unset = UNSET
    cc_yes_pct: float | None | Unset = UNSET
    cc_no_pct: float | None | Unset = UNSET
    spo_yes_votes_cast: int | None | Unset = UNSET
    spo_no_votes_cast: int | None | Unset = UNSET
    spo_abstain_votes_cast: int | None | Unset = UNSET
    spo_yes_vote_power: int | None | Unset = UNSET
    spo_no_vote_power: int | None | Unset = UNSET
    spo_abstain_vote_power: int | None | Unset = UNSET
    spo_not_voted_power: int | None | Unset = UNSET
    spo_yes_pct: float | None | Unset = UNSET
    spo_no_pct: float | None | Unset = UNSET
    not_voted_power: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch_no: int | None | Unset
        if isinstance(self.epoch_no, Unset):
            epoch_no = UNSET
        else:
            epoch_no = self.epoch_no

        yes_vote_power: int | None | Unset
        if isinstance(self.yes_vote_power, Unset):
            yes_vote_power = UNSET
        else:
            yes_vote_power = self.yes_vote_power

        no_vote_power: int | None | Unset
        if isinstance(self.no_vote_power, Unset):
            no_vote_power = UNSET
        else:
            no_vote_power = self.no_vote_power

        abstain_vote_power: int | None | Unset
        if isinstance(self.abstain_vote_power, Unset):
            abstain_vote_power = UNSET
        else:
            abstain_vote_power = self.abstain_vote_power

        yes_pct: float | None | Unset
        if isinstance(self.yes_pct, Unset):
            yes_pct = UNSET
        else:
            yes_pct = self.yes_pct

        no_pct: float | None | Unset
        if isinstance(self.no_pct, Unset):
            no_pct = UNSET
        else:
            no_pct = self.no_pct

        yes_votes_cast: int | None | Unset
        if isinstance(self.yes_votes_cast, Unset):
            yes_votes_cast = UNSET
        else:
            yes_votes_cast = self.yes_votes_cast

        no_votes_cast: int | None | Unset
        if isinstance(self.no_votes_cast, Unset):
            no_votes_cast = UNSET
        else:
            no_votes_cast = self.no_votes_cast

        abstain_votes_cast: int | None | Unset
        if isinstance(self.abstain_votes_cast, Unset):
            abstain_votes_cast = UNSET
        else:
            abstain_votes_cast = self.abstain_votes_cast

        always_no_confidence_vote_power: int | None | Unset
        if isinstance(self.always_no_confidence_vote_power, Unset):
            always_no_confidence_vote_power = UNSET
        else:
            always_no_confidence_vote_power = self.always_no_confidence_vote_power

        always_abstain_vote_power: int | None | Unset
        if isinstance(self.always_abstain_vote_power, Unset):
            always_abstain_vote_power = UNSET
        else:
            always_abstain_vote_power = self.always_abstain_vote_power

        cc_yes_votes: int | None | Unset
        if isinstance(self.cc_yes_votes, Unset):
            cc_yes_votes = UNSET
        else:
            cc_yes_votes = self.cc_yes_votes

        cc_no_votes: int | None | Unset
        if isinstance(self.cc_no_votes, Unset):
            cc_no_votes = UNSET
        else:
            cc_no_votes = self.cc_no_votes

        cc_abstain_votes: int | None | Unset
        if isinstance(self.cc_abstain_votes, Unset):
            cc_abstain_votes = UNSET
        else:
            cc_abstain_votes = self.cc_abstain_votes

        cc_threshold: int | None | Unset
        if isinstance(self.cc_threshold, Unset):
            cc_threshold = UNSET
        else:
            cc_threshold = self.cc_threshold

        cc_yes_pct: float | None | Unset
        if isinstance(self.cc_yes_pct, Unset):
            cc_yes_pct = UNSET
        else:
            cc_yes_pct = self.cc_yes_pct

        cc_no_pct: float | None | Unset
        if isinstance(self.cc_no_pct, Unset):
            cc_no_pct = UNSET
        else:
            cc_no_pct = self.cc_no_pct

        spo_yes_votes_cast: int | None | Unset
        if isinstance(self.spo_yes_votes_cast, Unset):
            spo_yes_votes_cast = UNSET
        else:
            spo_yes_votes_cast = self.spo_yes_votes_cast

        spo_no_votes_cast: int | None | Unset
        if isinstance(self.spo_no_votes_cast, Unset):
            spo_no_votes_cast = UNSET
        else:
            spo_no_votes_cast = self.spo_no_votes_cast

        spo_abstain_votes_cast: int | None | Unset
        if isinstance(self.spo_abstain_votes_cast, Unset):
            spo_abstain_votes_cast = UNSET
        else:
            spo_abstain_votes_cast = self.spo_abstain_votes_cast

        spo_yes_vote_power: int | None | Unset
        if isinstance(self.spo_yes_vote_power, Unset):
            spo_yes_vote_power = UNSET
        else:
            spo_yes_vote_power = self.spo_yes_vote_power

        spo_no_vote_power: int | None | Unset
        if isinstance(self.spo_no_vote_power, Unset):
            spo_no_vote_power = UNSET
        else:
            spo_no_vote_power = self.spo_no_vote_power

        spo_abstain_vote_power: int | None | Unset
        if isinstance(self.spo_abstain_vote_power, Unset):
            spo_abstain_vote_power = UNSET
        else:
            spo_abstain_vote_power = self.spo_abstain_vote_power

        spo_not_voted_power: int | None | Unset
        if isinstance(self.spo_not_voted_power, Unset):
            spo_not_voted_power = UNSET
        else:
            spo_not_voted_power = self.spo_not_voted_power

        spo_yes_pct: float | None | Unset
        if isinstance(self.spo_yes_pct, Unset):
            spo_yes_pct = UNSET
        else:
            spo_yes_pct = self.spo_yes_pct

        spo_no_pct: float | None | Unset
        if isinstance(self.spo_no_pct, Unset):
            spo_no_pct = UNSET
        else:
            spo_no_pct = self.spo_no_pct

        not_voted_power: int | None | Unset
        if isinstance(self.not_voted_power, Unset):
            not_voted_power = UNSET
        else:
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

        def _parse_epoch_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_no = _parse_epoch_no(d.pop("epochNo", UNSET))

        def _parse_yes_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        yes_vote_power = _parse_yes_vote_power(d.pop("yesVotePower", UNSET))

        def _parse_no_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        no_vote_power = _parse_no_vote_power(d.pop("noVotePower", UNSET))

        def _parse_abstain_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        abstain_vote_power = _parse_abstain_vote_power(d.pop("abstainVotePower", UNSET))

        def _parse_yes_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        yes_pct = _parse_yes_pct(d.pop("yesPct", UNSET))

        def _parse_no_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        no_pct = _parse_no_pct(d.pop("noPct", UNSET))

        def _parse_yes_votes_cast(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        yes_votes_cast = _parse_yes_votes_cast(d.pop("yesVotesCast", UNSET))

        def _parse_no_votes_cast(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        no_votes_cast = _parse_no_votes_cast(d.pop("noVotesCast", UNSET))

        def _parse_abstain_votes_cast(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        abstain_votes_cast = _parse_abstain_votes_cast(d.pop("abstainVotesCast", UNSET))

        def _parse_always_no_confidence_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        always_no_confidence_vote_power = _parse_always_no_confidence_vote_power(
            d.pop("alwaysNoConfidenceVotePower", UNSET)
        )

        def _parse_always_abstain_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        always_abstain_vote_power = _parse_always_abstain_vote_power(d.pop("alwaysAbstainVotePower", UNSET))

        def _parse_cc_yes_votes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cc_yes_votes = _parse_cc_yes_votes(d.pop("ccYesVotes", UNSET))

        def _parse_cc_no_votes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cc_no_votes = _parse_cc_no_votes(d.pop("ccNoVotes", UNSET))

        def _parse_cc_abstain_votes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cc_abstain_votes = _parse_cc_abstain_votes(d.pop("ccAbstainVotes", UNSET))

        def _parse_cc_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cc_threshold = _parse_cc_threshold(d.pop("ccThreshold", UNSET))

        def _parse_cc_yes_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cc_yes_pct = _parse_cc_yes_pct(d.pop("ccYesPct", UNSET))

        def _parse_cc_no_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cc_no_pct = _parse_cc_no_pct(d.pop("ccNoPct", UNSET))

        def _parse_spo_yes_votes_cast(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_yes_votes_cast = _parse_spo_yes_votes_cast(d.pop("spoYesVotesCast", UNSET))

        def _parse_spo_no_votes_cast(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_no_votes_cast = _parse_spo_no_votes_cast(d.pop("spoNoVotesCast", UNSET))

        def _parse_spo_abstain_votes_cast(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_abstain_votes_cast = _parse_spo_abstain_votes_cast(d.pop("spoAbstainVotesCast", UNSET))

        def _parse_spo_yes_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_yes_vote_power = _parse_spo_yes_vote_power(d.pop("spoYesVotePower", UNSET))

        def _parse_spo_no_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_no_vote_power = _parse_spo_no_vote_power(d.pop("spoNoVotePower", UNSET))

        def _parse_spo_abstain_vote_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_abstain_vote_power = _parse_spo_abstain_vote_power(d.pop("spoAbstainVotePower", UNSET))

        def _parse_spo_not_voted_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spo_not_voted_power = _parse_spo_not_voted_power(d.pop("spoNotVotedPower", UNSET))

        def _parse_spo_yes_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        spo_yes_pct = _parse_spo_yes_pct(d.pop("spoYesPct", UNSET))

        def _parse_spo_no_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        spo_no_pct = _parse_spo_no_pct(d.pop("spoNoPct", UNSET))

        def _parse_not_voted_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        not_voted_power = _parse_not_voted_power(d.pop("notVotedPower", UNSET))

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
