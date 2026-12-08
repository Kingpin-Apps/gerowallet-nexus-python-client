from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.key_earnings import KeyEarnings
    from ..models.payout import Payout


T = TypeVar("T", bound="PartnerEarningsResponse")


@_attrs_define
class PartnerEarningsResponse:
    """Aggregator swap earnings for the authenticated user's partner keys.

    Attributes:
        lifetime_lovelace (int | Unset): Everything ever accrued, in lovelace, paid or not. The number to show on a
            'total earned' counter. Example: 1250000000.
        paid_lovelace (int | Unset): Already paid out on-chain, in lovelace. Example: 1000000000.
        unpaid_lovelace (int | Unset): Accrued but not yet paid out, in lovelace. Includes amounts reserved to a payout
            that has not confirmed yet. Example: 250000000.
        keys (list[KeyEarnings] | Unset): Per-key breakdown. Empty when the caller holds no partner keys.
        payouts (list[Payout] | Unset): Your most recent payouts across every partner key, newest first, at most 50.
            Each on-chain payout transaction carries a CIP-20 message (metadata label 674) with one line "Nexus partner
            payout #<id>" per payout it pays, where <id> is the payout's id here, so a payment can be matched to its entry
            whatever address it was sent from. One transaction can pay several payouts, so look for the line with your id
            rather than reading the first line, and several of your payouts can share one txHash.
    """

    lifetime_lovelace: int | Unset = UNSET
    paid_lovelace: int | Unset = UNSET
    unpaid_lovelace: int | Unset = UNSET
    keys: list[KeyEarnings] | Unset = UNSET
    payouts: list[Payout] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lifetime_lovelace = self.lifetime_lovelace

        paid_lovelace = self.paid_lovelace

        unpaid_lovelace = self.unpaid_lovelace

        keys: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.keys, Unset):
            keys = []
            for keys_item_data in self.keys:
                keys_item = keys_item_data.to_dict()
                keys.append(keys_item)

        payouts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.payouts, Unset):
            payouts = []
            for payouts_item_data in self.payouts:
                payouts_item = payouts_item_data.to_dict()
                payouts.append(payouts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lifetime_lovelace is not UNSET:
            field_dict["lifetimeLovelace"] = lifetime_lovelace
        if paid_lovelace is not UNSET:
            field_dict["paidLovelace"] = paid_lovelace
        if unpaid_lovelace is not UNSET:
            field_dict["unpaidLovelace"] = unpaid_lovelace
        if keys is not UNSET:
            field_dict["keys"] = keys
        if payouts is not UNSET:
            field_dict["payouts"] = payouts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.key_earnings import KeyEarnings
        from ..models.payout import Payout

        d = dict(src_dict)
        lifetime_lovelace = d.pop("lifetimeLovelace", UNSET)

        paid_lovelace = d.pop("paidLovelace", UNSET)

        unpaid_lovelace = d.pop("unpaidLovelace", UNSET)

        _keys = d.pop("keys", UNSET)
        keys: list[KeyEarnings] | Unset = UNSET
        if _keys is not UNSET:
            keys = []
            for keys_item_data in _keys:
                keys_item = KeyEarnings.from_dict(keys_item_data)

                keys.append(keys_item)

        _payouts = d.pop("payouts", UNSET)
        payouts: list[Payout] | Unset = UNSET
        if _payouts is not UNSET:
            payouts = []
            for payouts_item_data in _payouts:
                payouts_item = Payout.from_dict(payouts_item_data)

                payouts.append(payouts_item)

        partner_earnings_response = cls(
            lifetime_lovelace=lifetime_lovelace,
            paid_lovelace=paid_lovelace,
            unpaid_lovelace=unpaid_lovelace,
            keys=keys,
            payouts=payouts,
        )

        partner_earnings_response.additional_properties = d
        return partner_earnings_response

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
