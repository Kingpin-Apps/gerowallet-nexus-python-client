from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_tx_token_balance_dto import SolanaTxTokenBalanceDto


T = TypeVar("T", bound="SolanaTransactionDto")


@_attrs_define
class SolanaTransactionDto:
    """Confirmed Solana transaction

    Attributes:
        signature (str | Unset):
        slot (int | Unset):
        block_time (int | None | Unset): Unix seconds
        success (bool | Unset):
        err (Any | Unset):
        fee (int | Unset): Fee in lamports
        version (str | Unset): "legacy" or "0"
        account_keys (list[str] | Unset):
        pre_balances (list[int] | Unset):
        post_balances (list[int] | Unset):
        pre_token_balances (list[SolanaTxTokenBalanceDto] | Unset):
        post_token_balances (list[SolanaTxTokenBalanceDto] | Unset):
        log_messages (list[str] | None | Unset):
        compute_units_consumed (int | None | Unset):
    """

    signature: str | Unset = UNSET
    slot: int | Unset = UNSET
    block_time: int | None | Unset = UNSET
    success: bool | Unset = UNSET
    err: Any | Unset = UNSET
    fee: int | Unset = UNSET
    version: str | Unset = UNSET
    account_keys: list[str] | Unset = UNSET
    pre_balances: list[int] | Unset = UNSET
    post_balances: list[int] | Unset = UNSET
    pre_token_balances: list[SolanaTxTokenBalanceDto] | Unset = UNSET
    post_token_balances: list[SolanaTxTokenBalanceDto] | Unset = UNSET
    log_messages: list[str] | None | Unset = UNSET
    compute_units_consumed: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        signature = self.signature

        slot = self.slot

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        success = self.success

        err = self.err

        fee = self.fee

        version = self.version

        account_keys: list[str] | Unset = UNSET
        if not isinstance(self.account_keys, Unset):
            account_keys = self.account_keys

        pre_balances: list[int] | Unset = UNSET
        if not isinstance(self.pre_balances, Unset):
            pre_balances = self.pre_balances

        post_balances: list[int] | Unset = UNSET
        if not isinstance(self.post_balances, Unset):
            post_balances = self.post_balances

        pre_token_balances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pre_token_balances, Unset):
            pre_token_balances = []
            for pre_token_balances_item_data in self.pre_token_balances:
                pre_token_balances_item = pre_token_balances_item_data.to_dict()
                pre_token_balances.append(pre_token_balances_item)

        post_token_balances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.post_token_balances, Unset):
            post_token_balances = []
            for post_token_balances_item_data in self.post_token_balances:
                post_token_balances_item = post_token_balances_item_data.to_dict()
                post_token_balances.append(post_token_balances_item)

        log_messages: list[str] | None | Unset
        if isinstance(self.log_messages, Unset):
            log_messages = UNSET
        elif isinstance(self.log_messages, list):
            log_messages = self.log_messages

        else:
            log_messages = self.log_messages

        compute_units_consumed: int | None | Unset
        if isinstance(self.compute_units_consumed, Unset):
            compute_units_consumed = UNSET
        else:
            compute_units_consumed = self.compute_units_consumed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if signature is not UNSET:
            field_dict["signature"] = signature
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if success is not UNSET:
            field_dict["success"] = success
        if err is not UNSET:
            field_dict["err"] = err
        if fee is not UNSET:
            field_dict["fee"] = fee
        if version is not UNSET:
            field_dict["version"] = version
        if account_keys is not UNSET:
            field_dict["accountKeys"] = account_keys
        if pre_balances is not UNSET:
            field_dict["preBalances"] = pre_balances
        if post_balances is not UNSET:
            field_dict["postBalances"] = post_balances
        if pre_token_balances is not UNSET:
            field_dict["preTokenBalances"] = pre_token_balances
        if post_token_balances is not UNSET:
            field_dict["postTokenBalances"] = post_token_balances
        if log_messages is not UNSET:
            field_dict["logMessages"] = log_messages
        if compute_units_consumed is not UNSET:
            field_dict["computeUnitsConsumed"] = compute_units_consumed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_tx_token_balance_dto import SolanaTxTokenBalanceDto

        d = dict(src_dict)
        signature = d.pop("signature", UNSET)

        slot = d.pop("slot", UNSET)

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        success = d.pop("success", UNSET)

        err = d.pop("err", UNSET)

        fee = d.pop("fee", UNSET)

        version = d.pop("version", UNSET)

        account_keys = cast(list[str], d.pop("accountKeys", UNSET))

        pre_balances = cast(list[int], d.pop("preBalances", UNSET))

        post_balances = cast(list[int], d.pop("postBalances", UNSET))

        _pre_token_balances = d.pop("preTokenBalances", UNSET)
        pre_token_balances: list[SolanaTxTokenBalanceDto] | Unset = UNSET
        if _pre_token_balances is not UNSET:
            pre_token_balances = []
            for pre_token_balances_item_data in _pre_token_balances:
                pre_token_balances_item = SolanaTxTokenBalanceDto.from_dict(pre_token_balances_item_data)

                pre_token_balances.append(pre_token_balances_item)

        _post_token_balances = d.pop("postTokenBalances", UNSET)
        post_token_balances: list[SolanaTxTokenBalanceDto] | Unset = UNSET
        if _post_token_balances is not UNSET:
            post_token_balances = []
            for post_token_balances_item_data in _post_token_balances:
                post_token_balances_item = SolanaTxTokenBalanceDto.from_dict(post_token_balances_item_data)

                post_token_balances.append(post_token_balances_item)

        def _parse_log_messages(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                log_messages_type_0 = cast(list[str], data)

                return log_messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        log_messages = _parse_log_messages(d.pop("logMessages", UNSET))

        def _parse_compute_units_consumed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        compute_units_consumed = _parse_compute_units_consumed(d.pop("computeUnitsConsumed", UNSET))

        solana_transaction_dto = cls(
            signature=signature,
            slot=slot,
            block_time=block_time,
            success=success,
            err=err,
            fee=fee,
            version=version,
            account_keys=account_keys,
            pre_balances=pre_balances,
            post_balances=post_balances,
            pre_token_balances=pre_token_balances,
            post_token_balances=post_token_balances,
            log_messages=log_messages,
            compute_units_consumed=compute_units_consumed,
        )

        solana_transaction_dto.additional_properties = d
        return solana_transaction_dto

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
