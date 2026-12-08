from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataAggregatorOrderStatus")


@_attrs_define
class MarketDataAggregatorOrderStatus:
    """
    Attributes:
        tx_hash (str | Unset):
        status (str | Unset):
        slot (int | Unset):
        error_message (str | Unset):
        expires_at (datetime.datetime | Unset):
    """

    tx_hash: str | Unset = UNSET
    status: str | Unset = UNSET
    slot: int | Unset = UNSET
    error_message: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        status = self.status

        slot = self.slot

        error_message = self.error_message

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if status is not UNSET:
            field_dict["status"] = status
        if slot is not UNSET:
            field_dict["slot"] = slot
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        status = d.pop("status", UNSET)

        slot = d.pop("slot", UNSET)

        error_message = d.pop("errorMessage", UNSET)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        market_data_aggregator_order_status = cls(
            tx_hash=tx_hash,
            status=status,
            slot=slot,
            error_message=error_message,
            expires_at=expires_at,
        )

        market_data_aggregator_order_status.additional_properties = d
        return market_data_aggregator_order_status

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
