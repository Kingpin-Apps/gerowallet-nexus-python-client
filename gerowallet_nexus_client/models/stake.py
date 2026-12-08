from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Stake")


@_attrs_define
class Stake:
    """Stake USDr into sUSDr

    Attributes:
        change_address (str): The staking wallet's bech32 address. Funds the order, receives change, and is the only key
            that can sign the result.
        amount (str): USDr to stake, smallest unit Example: 100000000.
        slippage_tolerance_bps (None | str | Unset): Optional slippage tolerance in basis points. Omit to take the SDK's
            default. Example: 50.
        utxos (list[str] | None | Unset): Optional. The wallet's spendable UTxOs as CIP-30 TransactionUnspentOutput CBOR
            hex, across all its addresses: 1-500, 900,000 hex characters in total at most. Omit to use the UTxOs at
            changeAddress only.
    """

    change_address: str
    amount: str
    slippage_tolerance_bps: None | str | Unset = UNSET
    utxos: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        change_address = self.change_address

        amount = self.amount

        slippage_tolerance_bps: None | str | Unset
        if isinstance(self.slippage_tolerance_bps, Unset):
            slippage_tolerance_bps = UNSET
        else:
            slippage_tolerance_bps = self.slippage_tolerance_bps

        utxos: list[str] | None | Unset
        if isinstance(self.utxos, Unset):
            utxos = UNSET
        elif isinstance(self.utxos, list):
            utxos = self.utxos

        else:
            utxos = self.utxos

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changeAddress": change_address,
                "amount": amount,
            }
        )
        if slippage_tolerance_bps is not UNSET:
            field_dict["slippageToleranceBps"] = slippage_tolerance_bps
        if utxos is not UNSET:
            field_dict["utxos"] = utxos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        change_address = d.pop("changeAddress")

        amount = d.pop("amount")

        def _parse_slippage_tolerance_bps(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slippage_tolerance_bps = _parse_slippage_tolerance_bps(d.pop("slippageToleranceBps", UNSET))

        def _parse_utxos(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                utxos_type_0 = cast(list[str], data)

                return utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        utxos = _parse_utxos(d.pop("utxos", UNSET))

        stake = cls(
            change_address=change_address,
            amount=amount,
            slippage_tolerance_bps=slippage_tolerance_bps,
            utxos=utxos,
        )

        stake.additional_properties = d
        return stake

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
