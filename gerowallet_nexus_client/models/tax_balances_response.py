from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_balances_response_utxo_type_0 import TaxBalancesResponseUtxoType0


T = TypeVar("T", bound="TaxBalancesResponse")


@_attrs_define
class TaxBalancesResponse:
    """
    Attributes:
        wallet (None | str | Unset):
        at (datetime.datetime | None | Unset):
        slot (int | None | Unset):
        utxo (None | TaxBalancesResponseUtxoType0 | Unset): Raw units per unit (lovelace, or policy id + asset name
            hex), as integer strings
        reward_account (None | str | Unset): Reward account balance in lovelace, an integer string
    """

    wallet: None | str | Unset = UNSET
    at: datetime.datetime | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    utxo: None | TaxBalancesResponseUtxoType0 | Unset = UNSET
    reward_account: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tax_balances_response_utxo_type_0 import TaxBalancesResponseUtxoType0

        wallet: None | str | Unset
        if isinstance(self.wallet, Unset):
            wallet = UNSET
        else:
            wallet = self.wallet

        at: None | str | Unset
        if isinstance(self.at, Unset):
            at = UNSET
        elif isinstance(self.at, datetime.datetime):
            at = self.at.isoformat()
        else:
            at = self.at

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        utxo: dict[str, Any] | None | Unset
        if isinstance(self.utxo, Unset):
            utxo = UNSET
        elif isinstance(self.utxo, TaxBalancesResponseUtxoType0):
            utxo = self.utxo.to_dict()
        else:
            utxo = self.utxo

        reward_account: None | str | Unset
        if isinstance(self.reward_account, Unset):
            reward_account = UNSET
        else:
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
        from ..models.tax_balances_response_utxo_type_0 import TaxBalancesResponseUtxoType0

        d = dict(src_dict)

        def _parse_wallet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wallet = _parse_wallet(d.pop("wallet", UNSET))

        def _parse_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                at_type_0 = datetime.datetime.fromisoformat(data)

                return at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        at = _parse_at(d.pop("at", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_utxo(data: object) -> None | TaxBalancesResponseUtxoType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                utxo_type_0 = TaxBalancesResponseUtxoType0.from_dict(data)

                return utxo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaxBalancesResponseUtxoType0 | Unset, data)

        utxo = _parse_utxo(d.pop("utxo", UNSET))

        def _parse_reward_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_account = _parse_reward_account(d.pop("rewardAccount", UNSET))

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
