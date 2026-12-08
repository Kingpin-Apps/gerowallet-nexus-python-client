from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval import Approval
    from ..models.transfer import Transfer


T = TypeVar("T", bound="HistoryItem")


@_attrs_define
class HistoryItem:
    """
    Attributes:
        hash_ (str | Unset):
        block_number (int | Unset):
        block_hash (str | Unset):
        timestamp (int | Unset):
        from_ (str | Unset):
        to (str | Unset):
        value (str | Unset):
        nonce (str | Unset):
        status (str | Unset):
        gas_used (str | Unset):
        effective_gas_price (str | Unset):
        l_1_fee (str | Unset):
        input_ (str | Unset):
        transfers (list[Transfer] | Unset):
        approvals (list[Approval] | Unset):
    """

    hash_: str | Unset = UNSET
    block_number: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    timestamp: int | Unset = UNSET
    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    value: str | Unset = UNSET
    nonce: str | Unset = UNSET
    status: str | Unset = UNSET
    gas_used: str | Unset = UNSET
    effective_gas_price: str | Unset = UNSET
    l_1_fee: str | Unset = UNSET
    input_: str | Unset = UNSET
    transfers: list[Transfer] | Unset = UNSET
    approvals: list[Approval] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        block_number = self.block_number

        block_hash = self.block_hash

        timestamp = self.timestamp

        from_ = self.from_

        to = self.to

        value = self.value

        nonce = self.nonce

        status = self.status

        gas_used = self.gas_used

        effective_gas_price = self.effective_gas_price

        l_1_fee = self.l_1_fee

        input_ = self.input_

        transfers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.transfers, Unset):
            transfers = []
            for transfers_item_data in self.transfers:
                transfers_item = transfers_item_data.to_dict()
                transfers.append(transfers_item)

        approvals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.approvals, Unset):
            approvals = []
            for approvals_item_data in self.approvals:
                approvals_item = approvals_item_data.to_dict()
                approvals.append(approvals_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if block_number is not UNSET:
            field_dict["blockNumber"] = block_number
        if block_hash is not UNSET:
            field_dict["blockHash"] = block_hash
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if value is not UNSET:
            field_dict["value"] = value
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if status is not UNSET:
            field_dict["status"] = status
        if gas_used is not UNSET:
            field_dict["gasUsed"] = gas_used
        if effective_gas_price is not UNSET:
            field_dict["effectiveGasPrice"] = effective_gas_price
        if l_1_fee is not UNSET:
            field_dict["l1Fee"] = l_1_fee
        if input_ is not UNSET:
            field_dict["input"] = input_
        if transfers is not UNSET:
            field_dict["transfers"] = transfers
        if approvals is not UNSET:
            field_dict["approvals"] = approvals

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approval import Approval
        from ..models.transfer import Transfer

        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        block_number = d.pop("blockNumber", UNSET)

        block_hash = d.pop("blockHash", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        value = d.pop("value", UNSET)

        nonce = d.pop("nonce", UNSET)

        status = d.pop("status", UNSET)

        gas_used = d.pop("gasUsed", UNSET)

        effective_gas_price = d.pop("effectiveGasPrice", UNSET)

        l_1_fee = d.pop("l1Fee", UNSET)

        input_ = d.pop("input", UNSET)

        _transfers = d.pop("transfers", UNSET)
        transfers: list[Transfer] | Unset = UNSET
        if _transfers is not UNSET:
            transfers = []
            for transfers_item_data in _transfers:
                transfers_item = Transfer.from_dict(transfers_item_data)

                transfers.append(transfers_item)

        _approvals = d.pop("approvals", UNSET)
        approvals: list[Approval] | Unset = UNSET
        if _approvals is not UNSET:
            approvals = []
            for approvals_item_data in _approvals:
                approvals_item = Approval.from_dict(approvals_item_data)

                approvals.append(approvals_item)

        history_item = cls(
            hash_=hash_,
            block_number=block_number,
            block_hash=block_hash,
            timestamp=timestamp,
            from_=from_,
            to=to,
            value=value,
            nonce=nonce,
            status=status,
            gas_used=gas_used,
            effective_gas_price=effective_gas_price,
            l_1_fee=l_1_fee,
            input_=input_,
            transfers=transfers,
            approvals=approvals,
        )

        history_item.additional_properties = d
        return history_item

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
