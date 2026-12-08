from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_choice import FeeChoice


T = TypeVar("T", bound="QuoteRequest")


@_attrs_define
class QuoteRequest:
    """
    Attributes:
        from_ (str | Unset):
        to (str | Unset):
        value (str | Unset):
        data (str | Unset):
        nonce (str | Unset):
        chain_id (int | Unset):
        fee (FeeChoice | Unset):
        mode (str | Unset):
    """

    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    value: str | Unset = UNSET
    data: str | Unset = UNSET
    nonce: str | Unset = UNSET
    chain_id: int | Unset = UNSET
    fee: FeeChoice | Unset = UNSET
    mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        value = self.value

        data = self.data

        nonce = self.nonce

        chain_id = self.chain_id

        fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee, Unset):
            fee = self.fee.to_dict()

        mode = self.mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if value is not UNSET:
            field_dict["value"] = value
        if data is not UNSET:
            field_dict["data"] = data
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if chain_id is not UNSET:
            field_dict["chainId"] = chain_id
        if fee is not UNSET:
            field_dict["fee"] = fee
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_choice import FeeChoice

        d = dict(src_dict)
        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        value = d.pop("value", UNSET)

        data = d.pop("data", UNSET)

        nonce = d.pop("nonce", UNSET)

        chain_id = d.pop("chainId", UNSET)

        _fee = d.pop("fee", UNSET)
        fee: FeeChoice | Unset
        if isinstance(_fee, Unset):
            fee = UNSET
        else:
            fee = FeeChoice.from_dict(_fee)

        mode = d.pop("mode", UNSET)

        quote_request = cls(
            from_=from_,
            to=to,
            value=value,
            data=data,
            nonce=nonce,
            chain_id=chain_id,
            fee=fee,
            mode=mode,
        )

        quote_request.additional_properties = d
        return quote_request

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
