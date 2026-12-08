from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataSubmitTxResponse")


@_attrs_define
class MarketDataSubmitTxResponse:
    """
    Attributes:
        tx_hash (str | Unset):
        status (str | Unset):
        tracking_url (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    status: str | Unset = UNSET
    tracking_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        status = self.status

        tracking_url = self.tracking_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if status is not UNSET:
            field_dict["status"] = status
        if tracking_url is not UNSET:
            field_dict["trackingUrl"] = tracking_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("txHash", UNSET)

        status = d.pop("status", UNSET)

        tracking_url = d.pop("trackingUrl", UNSET)

        market_data_submit_tx_response = cls(
            tx_hash=tx_hash,
            status=status,
            tracking_url=tracking_url,
        )

        market_data_submit_tx_response.additional_properties = d
        return market_data_submit_tx_response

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
