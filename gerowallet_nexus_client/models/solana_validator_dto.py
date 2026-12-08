from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaValidatorDto")


@_attrs_define
class SolanaValidatorDto:
    """
    Attributes:
        vote_pubkey (None | str | Unset): Vote account: the address a stake is delegated to
        node_pubkey (None | str | Unset): Validator identity
        name (None | str | Unset): Name the validator published (self-declared, third-party text); null when none
        website (None | str | Unset): Website the validator published (https only); null when none
        icon_url (None | str | Unset): Icon URL the validator published (https only); null when none
        details (None | str | Unset): Description the validator published (third-party text); null when none
        commission (int | None | Unset): Commission on rewards, percent
        activated_stake (None | str | Unset): Active stake delegated to it, lamports, decimal string
        delinquent (bool | None | Unset): True when it has stopped voting recently (it earns nothing)
        last_vote (int | None | Unset): Last slot it voted on
        last_epoch_credits (int | None | Unset): Vote credits earned in the last completed epoch (higher is better)
    """

    vote_pubkey: None | str | Unset = UNSET
    node_pubkey: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    website: None | str | Unset = UNSET
    icon_url: None | str | Unset = UNSET
    details: None | str | Unset = UNSET
    commission: int | None | Unset = UNSET
    activated_stake: None | str | Unset = UNSET
    delinquent: bool | None | Unset = UNSET
    last_vote: int | None | Unset = UNSET
    last_epoch_credits: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vote_pubkey: None | str | Unset
        if isinstance(self.vote_pubkey, Unset):
            vote_pubkey = UNSET
        else:
            vote_pubkey = self.vote_pubkey

        node_pubkey: None | str | Unset
        if isinstance(self.node_pubkey, Unset):
            node_pubkey = UNSET
        else:
            node_pubkey = self.node_pubkey

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        website: None | str | Unset
        if isinstance(self.website, Unset):
            website = UNSET
        else:
            website = self.website

        icon_url: None | str | Unset
        if isinstance(self.icon_url, Unset):
            icon_url = UNSET
        else:
            icon_url = self.icon_url

        details: None | str | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        else:
            details = self.details

        commission: int | None | Unset
        if isinstance(self.commission, Unset):
            commission = UNSET
        else:
            commission = self.commission

        activated_stake: None | str | Unset
        if isinstance(self.activated_stake, Unset):
            activated_stake = UNSET
        else:
            activated_stake = self.activated_stake

        delinquent: bool | None | Unset
        if isinstance(self.delinquent, Unset):
            delinquent = UNSET
        else:
            delinquent = self.delinquent

        last_vote: int | None | Unset
        if isinstance(self.last_vote, Unset):
            last_vote = UNSET
        else:
            last_vote = self.last_vote

        last_epoch_credits: int | None | Unset
        if isinstance(self.last_epoch_credits, Unset):
            last_epoch_credits = UNSET
        else:
            last_epoch_credits = self.last_epoch_credits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vote_pubkey is not UNSET:
            field_dict["votePubkey"] = vote_pubkey
        if node_pubkey is not UNSET:
            field_dict["nodePubkey"] = node_pubkey
        if name is not UNSET:
            field_dict["name"] = name
        if website is not UNSET:
            field_dict["website"] = website
        if icon_url is not UNSET:
            field_dict["iconUrl"] = icon_url
        if details is not UNSET:
            field_dict["details"] = details
        if commission is not UNSET:
            field_dict["commission"] = commission
        if activated_stake is not UNSET:
            field_dict["activatedStake"] = activated_stake
        if delinquent is not UNSET:
            field_dict["delinquent"] = delinquent
        if last_vote is not UNSET:
            field_dict["lastVote"] = last_vote
        if last_epoch_credits is not UNSET:
            field_dict["lastEpochCredits"] = last_epoch_credits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_vote_pubkey(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vote_pubkey = _parse_vote_pubkey(d.pop("votePubkey", UNSET))

        def _parse_node_pubkey(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        node_pubkey = _parse_node_pubkey(d.pop("nodePubkey", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_website(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        website = _parse_website(d.pop("website", UNSET))

        def _parse_icon_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon_url = _parse_icon_url(d.pop("iconUrl", UNSET))

        def _parse_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        details = _parse_details(d.pop("details", UNSET))

        def _parse_commission(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        commission = _parse_commission(d.pop("commission", UNSET))

        def _parse_activated_stake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activated_stake = _parse_activated_stake(d.pop("activatedStake", UNSET))

        def _parse_delinquent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        delinquent = _parse_delinquent(d.pop("delinquent", UNSET))

        def _parse_last_vote(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_vote = _parse_last_vote(d.pop("lastVote", UNSET))

        def _parse_last_epoch_credits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_epoch_credits = _parse_last_epoch_credits(d.pop("lastEpochCredits", UNSET))

        solana_validator_dto = cls(
            vote_pubkey=vote_pubkey,
            node_pubkey=node_pubkey,
            name=name,
            website=website,
            icon_url=icon_url,
            details=details,
            commission=commission,
            activated_stake=activated_stake,
            delinquent=delinquent,
            last_vote=last_vote,
            last_epoch_credits=last_epoch_credits,
        )

        solana_validator_dto.additional_properties = d
        return solana_validator_dto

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
