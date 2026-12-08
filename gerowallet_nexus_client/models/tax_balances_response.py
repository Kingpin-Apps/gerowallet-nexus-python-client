from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_balances_response_utxo import TaxBalancesResponseUtxo


T = TypeVar("T", bound="TaxBalancesResponse")


@_attrs_define
class TaxBalancesResponse:
    """
    Attributes:
        wallet (str | Unset):
        at (datetime.datetime | Unset):
        slot (int | Unset):
        utxo (TaxBalancesResponseUtxo | Unset): Raw units per unit (lovelace, or policy id + asset name hex), as integer
            strings
        reward_account (str | Unset): Reward account balance in lovelace, an integer string
    """

    wallet: str | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    slot: int | Unset = UNSET
    utxo: TaxBalancesResponseUtxo | Unset = UNSET
    reward_account: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        wallet = self.wallet

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        slot = self.slot

        utxo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.utxo, Unset):
            utxo = self.utxo.to_dict()

        reward_account = self.reward_account

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if wallet is not UNSET:
            field_dict["wallet"] = wallet
        if at is not UNSET:
            field_dict["at"] = at
        if slot is not UNSET:
            field_dict["slot"] = slot
        if utxo is not UNSET:
            field_dict["utxo"] = utxo
        if reward_account is not UNSET:
            field_dict["rewardAccount"] = reward_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tax_balances_response_utxo import TaxBalancesResponseUtxo

        d = dict(src_dict)
        wallet = d.pop("wallet", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        slot = d.pop("slot", UNSET)

        _utxo = d.pop("utxo", UNSET)
        utxo: TaxBalancesResponseUtxo | Unset
        if isinstance(_utxo, Unset):
            utxo = UNSET
        else:
            utxo = TaxBalancesResponseUtxo.from_dict(_utxo)

        reward_account = d.pop("rewardAccount", UNSET)

        tax_balances_response = cls(
            wallet=wallet,
            at=at,
            slot=slot,
            utxo=utxo,
            reward_account=reward_account,
        )

        tax_balances_response.additional_properties = d
        return tax_balances_response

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
