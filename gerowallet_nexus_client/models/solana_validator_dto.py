from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaValidatorDto")


@_attrs_define
class SolanaValidatorDto:
    """
    Attributes:
        vote_pubkey (str | Unset): Vote account: the address a stake is delegated to
        node_pubkey (str | Unset): Validator identity
        name (str | Unset): Name the validator published (self-declared, third-party text); null when none
        website (str | Unset): Website the validator published (https only); null when none
        icon_url (str | Unset): Icon URL the validator published (https only); null when none
        details (str | Unset): Description the validator published (third-party text); null when none
        commission (int | Unset): Commission on rewards, percent
        activated_stake (str | Unset): Active stake delegated to it, lamports, decimal string
        delinquent (bool | Unset): True when it has stopped voting recently (it earns nothing)
        last_vote (int | Unset): Last slot it voted on
        last_epoch_credits (int | Unset): Vote credits earned in the last completed epoch (higher is better)
    """

    vote_pubkey: str | Unset = UNSET
    node_pubkey: str | Unset = UNSET
    name: str | Unset = UNSET
    website: str | Unset = UNSET
    icon_url: str | Unset = UNSET
    details: str | Unset = UNSET
    commission: int | Unset = UNSET
    activated_stake: str | Unset = UNSET
    delinquent: bool | Unset = UNSET
    last_vote: int | Unset = UNSET
    last_epoch_credits: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vote_pubkey = self.vote_pubkey

        node_pubkey = self.node_pubkey

        name = self.name

        website = self.website

        icon_url = self.icon_url

        details = self.details

        commission = self.commission

        activated_stake = self.activated_stake

        delinquent = self.delinquent

        last_vote = self.last_vote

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
        vote_pubkey = d.pop("votePubkey", UNSET)

        node_pubkey = d.pop("nodePubkey", UNSET)

        name = d.pop("name", UNSET)

        website = d.pop("website", UNSET)

        icon_url = d.pop("iconUrl", UNSET)

        details = d.pop("details", UNSET)

        commission = d.pop("commission", UNSET)

        activated_stake = d.pop("activatedStake", UNSET)

        delinquent = d.pop("delinquent", UNSET)

        last_vote = d.pop("lastVote", UNSET)

        last_epoch_credits = d.pop("lastEpochCredits", UNSET)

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
