from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataBuildTxResponse")


@_attrs_define
class MarketDataBuildTxResponse:
    """
    Attributes:
        unsigned_tx_cbor (None | str | Unset):
        tx_body_hash (None | str | Unset):
        fee_lovelace (int | None | Unset):
        applied_fee_rate (float | None | Unset):
        aggregator_fee_lovelace (int | None | Unset):
        partner_fee_lovelace (int | None | Unset):
        partner_payout_address (None | str | Unset):
    """

    unsigned_tx_cbor: None | str | Unset = UNSET
    tx_body_hash: None | str | Unset = UNSET
    fee_lovelace: int | None | Unset = UNSET
    applied_fee_rate: float | None | Unset = UNSET
    aggregator_fee_lovelace: int | None | Unset = UNSET
    partner_fee_lovelace: int | None | Unset = UNSET
    partner_payout_address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unsigned_tx_cbor: None | str | Unset
        if isinstance(self.unsigned_tx_cbor, Unset):
            unsigned_tx_cbor = UNSET
        else:
            unsigned_tx_cbor = self.unsigned_tx_cbor

        tx_body_hash: None | str | Unset
        if isinstance(self.tx_body_hash, Unset):
            tx_body_hash = UNSET
        else:
            tx_body_hash = self.tx_body_hash

        fee_lovelace: int | None | Unset
        if isinstance(self.fee_lovelace, Unset):
            fee_lovelace = UNSET
        else:
            fee_lovelace = self.fee_lovelace

        applied_fee_rate: float | None | Unset
        if isinstance(self.applied_fee_rate, Unset):
            applied_fee_rate = UNSET
        else:
            applied_fee_rate = self.applied_fee_rate

        aggregator_fee_lovelace: int | None | Unset
        if isinstance(self.aggregator_fee_lovelace, Unset):
            aggregator_fee_lovelace = UNSET
        else:
            aggregator_fee_lovelace = self.aggregator_fee_lovelace

        partner_fee_lovelace: int | None | Unset
        if isinstance(self.partner_fee_lovelace, Unset):
            partner_fee_lovelace = UNSET
        else:
            partner_fee_lovelace = self.partner_fee_lovelace

        partner_payout_address: None | str | Unset
        if isinstance(self.partner_payout_address, Unset):
            partner_payout_address = UNSET
        else:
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

        def _parse_unsigned_tx_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unsigned_tx_cbor = _parse_unsigned_tx_cbor(d.pop("unsignedTxCbor", UNSET))

        def _parse_tx_body_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_body_hash = _parse_tx_body_hash(d.pop("txBodyHash", UNSET))

        def _parse_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee_lovelace = _parse_fee_lovelace(d.pop("feeLovelace", UNSET))

        def _parse_applied_fee_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        applied_fee_rate = _parse_applied_fee_rate(d.pop("appliedFeeRate", UNSET))

        def _parse_aggregator_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        aggregator_fee_lovelace = _parse_aggregator_fee_lovelace(d.pop("aggregatorFeeLovelace", UNSET))

        def _parse_partner_fee_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        partner_fee_lovelace = _parse_partner_fee_lovelace(d.pop("partnerFeeLovelace", UNSET))

        def _parse_partner_payout_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_payout_address = _parse_partner_payout_address(d.pop("partnerPayoutAddress", UNSET))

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
