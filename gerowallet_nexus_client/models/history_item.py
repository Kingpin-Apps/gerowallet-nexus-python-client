from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        hash_ (None | str | Unset):
        block_number (int | None | Unset):
        block_hash (None | str | Unset):
        timestamp (int | None | Unset):
        from_ (None | str | Unset):
        to (None | str | Unset):
        value (None | str | Unset):
        nonce (None | str | Unset):
        status (None | str | Unset):
        gas_used (None | str | Unset):
        effective_gas_price (None | str | Unset):
        l_1_fee (None | str | Unset):
        input_ (None | str | Unset):
        transfers (list[Transfer] | None | Unset):
        approvals (list[Approval] | None | Unset):
    """

    hash_: None | str | Unset = UNSET
    block_number: int | None | Unset = UNSET
    block_hash: None | str | Unset = UNSET
    timestamp: int | None | Unset = UNSET
    from_: None | str | Unset = UNSET
    to: None | str | Unset = UNSET
    value: None | str | Unset = UNSET
    nonce: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    gas_used: None | str | Unset = UNSET
    effective_gas_price: None | str | Unset = UNSET
    l_1_fee: None | str | Unset = UNSET
    input_: None | str | Unset = UNSET
    transfers: list[Transfer] | None | Unset = UNSET
    approvals: list[Approval] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        block_number: int | None | Unset
        if isinstance(self.block_number, Unset):
            block_number = UNSET
        else:
            block_number = self.block_number

        block_hash: None | str | Unset
        if isinstance(self.block_hash, Unset):
            block_hash = UNSET
        else:
            block_hash = self.block_hash

        timestamp: int | None | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        else:
            from_ = self.from_

        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        else:
            to = self.to

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        nonce: None | str | Unset
        if isinstance(self.nonce, Unset):
            nonce = UNSET
        else:
            nonce = self.nonce

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        gas_used: None | str | Unset
        if isinstance(self.gas_used, Unset):
            gas_used = UNSET
        else:
            gas_used = self.gas_used

        effective_gas_price: None | str | Unset
        if isinstance(self.effective_gas_price, Unset):
            effective_gas_price = UNSET
        else:
            effective_gas_price = self.effective_gas_price

        l_1_fee: None | str | Unset
        if isinstance(self.l_1_fee, Unset):
            l_1_fee = UNSET
        else:
            l_1_fee = self.l_1_fee

        input_: None | str | Unset
        if isinstance(self.input_, Unset):
            input_ = UNSET
        else:
            input_ = self.input_

        transfers: list[dict[str, Any]] | None | Unset
        if isinstance(self.transfers, Unset):
            transfers = UNSET
        elif isinstance(self.transfers, list):
            transfers = []
            for transfers_type_0_item_data in self.transfers:
                transfers_type_0_item = transfers_type_0_item_data.to_dict()
                transfers.append(transfers_type_0_item)

        else:
            transfers = self.transfers

        approvals: list[dict[str, Any]] | None | Unset
        if isinstance(self.approvals, Unset):
            approvals = UNSET
        elif isinstance(self.approvals, list):
            approvals = []
            for approvals_type_0_item_data in self.approvals:
                approvals_type_0_item = approvals_type_0_item_data.to_dict()
                approvals.append(approvals_type_0_item)

        else:
            approvals = self.approvals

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

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_block_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_number = _parse_block_number(d.pop("blockNumber", UNSET))

        def _parse_block_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_hash = _parse_block_hash(d.pop("blockHash", UNSET))

        def _parse_timestamp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_from_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))

        def _parse_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to = _parse_to(d.pop("to", UNSET))

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_nonce(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nonce = _parse_nonce(d.pop("nonce", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_gas_used(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gas_used = _parse_gas_used(d.pop("gasUsed", UNSET))

        def _parse_effective_gas_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effective_gas_price = _parse_effective_gas_price(d.pop("effectiveGasPrice", UNSET))

        def _parse_l_1_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        l_1_fee = _parse_l_1_fee(d.pop("l1Fee", UNSET))

        def _parse_input_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_transfers(data: object) -> list[Transfer] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                transfers_type_0 = []
                _transfers_type_0 = data
                for transfers_type_0_item_data in _transfers_type_0:
                    transfers_type_0_item = Transfer.from_dict(transfers_type_0_item_data)

                    transfers_type_0.append(transfers_type_0_item)

                return transfers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Transfer] | None | Unset, data)

        transfers = _parse_transfers(d.pop("transfers", UNSET))

        def _parse_approvals(data: object) -> list[Approval] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                approvals_type_0 = []
                _approvals_type_0 = data
                for approvals_type_0_item_data in _approvals_type_0:
                    approvals_type_0_item = Approval.from_dict(approvals_type_0_item_data)

                    approvals_type_0.append(approvals_type_0_item)

                return approvals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Approval] | None | Unset, data)

        approvals = _parse_approvals(d.pop("approvals", UNSET))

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
