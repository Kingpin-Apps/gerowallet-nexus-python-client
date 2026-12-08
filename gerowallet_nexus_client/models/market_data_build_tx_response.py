from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataBuildTxResponse")


@_attrs_define
class MarketDataBuildTxResponse:
    """
    Attributes:
        unsigned_tx_cbor (str | Unset):
        tx_body_hash (str | Unset):
        fee_lovelace (int | Unset):
        applied_fee_rate (float | Unset):
        aggregator_fee_lovelace (int | Unset):
        partner_fee_lovelace (int | Unset):
        partner_payout_address (str | Unset):
    """

    unsigned_tx_cbor: str | Unset = UNSET
    tx_body_hash: str | Unset = UNSET
    fee_lovelace: int | Unset = UNSET
    applied_fee_rate: float | Unset = UNSET
    aggregator_fee_lovelace: int | Unset = UNSET
    partner_fee_lovelace: int | Unset = UNSET
    partner_payout_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unsigned_tx_cbor = self.unsigned_tx_cbor

        tx_body_hash = self.tx_body_hash

        fee_lovelace = self.fee_lovelace

        applied_fee_rate = self.applied_fee_rate

        aggregator_fee_lovelace = self.aggregator_fee_lovelace

        partner_fee_lovelace = self.partner_fee_lovelace

        partner_payout_address = self.partner_payout_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unsigned_tx_cbor is not UNSET:
            field_dict["unsignedTxCbor"] = unsigned_tx_cbor
        if tx_body_hash is not UNSET:
            field_dict["txBodyHash"] = tx_body_hash
        if fee_lovelace is not UNSET:
            field_dict["feeLovelace"] = fee_lovelace
        if applied_fee_rate is not UNSET:
            field_dict["appliedFeeRate"] = applied_fee_rate
        if aggregator_fee_lovelace is not UNSET:
            field_dict["aggregatorFeeLovelace"] = aggregator_fee_lovelace
        if partner_fee_lovelace is not UNSET:
            field_dict["partnerFeeLovelace"] = partner_fee_lovelace
        if partner_payout_address is not UNSET:
            field_dict["partnerPayoutAddress"] = partner_payout_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unsigned_tx_cbor = d.pop("unsignedTxCbor", UNSET)

        tx_body_hash = d.pop("txBodyHash", UNSET)

        fee_lovelace = d.pop("feeLovelace", UNSET)

        applied_fee_rate = d.pop("appliedFeeRate", UNSET)

        aggregator_fee_lovelace = d.pop("aggregatorFeeLovelace", UNSET)

        partner_fee_lovelace = d.pop("partnerFeeLovelace", UNSET)

        partner_payout_address = d.pop("partnerPayoutAddress", UNSET)

        market_data_build_tx_response = cls(
            unsigned_tx_cbor=unsigned_tx_cbor,
            tx_body_hash=tx_body_hash,
            fee_lovelace=fee_lovelace,
            applied_fee_rate=applied_fee_rate,
            aggregator_fee_lovelace=aggregator_fee_lovelace,
            partner_fee_lovelace=partner_fee_lovelace,
            partner_payout_address=partner_payout_address,
        )

        market_data_build_tx_response.additional_properties = d
        return market_data_build_tx_response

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
