from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_account_dto import SolanaAccountDto
    from ..models.solana_accounts_dto import SolanaAccountsDto


T = TypeVar("T", bound="SolanaSimulationDto")


@_attrs_define
class SolanaSimulationDto:
    """Simulation of a transaction: outcome, logs and the requested accounts before and after

    Attributes:
        slot (int | None | Unset): Slot the simulation ran at Example: 312345679.
        success (bool | None | Unset):
        err (Any | None | Unset): The runtime error when success is false, as returned by RPC
        logs (list[str] | None | Unset): Program log lines (the node truncates long logs)
        units_consumed (int | None | Unset): Compute units the transaction consumed
        before (None | SolanaAccountsDto | Unset): The requested accounts as they were before the simulation (read just
            before it)
        after (list[SolanaAccountDto] | None | Unset): The requested accounts as the simulation left them (at `slot`),
            in the order requested. Null when the simulation failed. An account the transaction did not load is given as it
            was before (unchanged); a closed account appears with 0 lamports
    """

    slot: int | None | Unset = UNSET
    success: bool | None | Unset = UNSET
    err: Any | None | Unset = UNSET
    logs: list[str] | None | Unset = UNSET
    units_consumed: int | None | Unset = UNSET
    before: None | SolanaAccountsDto | Unset = UNSET
    after: list[SolanaAccountDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.solana_accounts_dto import SolanaAccountsDto

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        success: bool | None | Unset
        if isinstance(self.success, Unset):
            success = UNSET
        else:
            success = self.success

        err: Any | None | Unset
        if isinstance(self.err, Unset):
            err = UNSET
        else:
            err = self.err

        logs: list[str] | None | Unset
        if isinstance(self.logs, Unset):
            logs = UNSET
        elif isinstance(self.logs, list):
            logs = self.logs

        else:
            logs = self.logs

        units_consumed: int | None | Unset
        if isinstance(self.units_consumed, Unset):
            units_consumed = UNSET
        else:
            units_consumed = self.units_consumed

        before: dict[str, Any] | None | Unset
        if isinstance(self.before, Unset):
            before = UNSET
        elif isinstance(self.before, SolanaAccountsDto):
            before = self.before.to_dict()
        else:
            before = self.before

        after: list[dict[str, Any]] | None | Unset
        if isinstance(self.after, Unset):
            after = UNSET
        elif isinstance(self.after, list):
            after = []
            for after_type_0_item_data in self.after:
                after_type_0_item = after_type_0_item_data.to_dict()
                after.append(after_type_0_item)

        else:
            after = self.after

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot is not UNSET:
            field_dict["slot"] = slot
        if success is not UNSET:
            field_dict["success"] = success
        if err is not UNSET:
            field_dict["err"] = err
        if logs is not UNSET:
            field_dict["logs"] = logs
        if units_consumed is not UNSET:
            field_dict["unitsConsumed"] = units_consumed
        if before is not UNSET:
            field_dict["before"] = before
        if after is not UNSET:
            field_dict["after"] = after

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_account_dto import SolanaAccountDto
        from ..models.solana_accounts_dto import SolanaAccountsDto

        d = dict(src_dict)

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_success(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        success = _parse_success(d.pop("success", UNSET))

        def _parse_err(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        err = _parse_err(d.pop("err", UNSET))

        def _parse_logs(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                logs_type_0 = cast(list[str], data)

                return logs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        logs = _parse_logs(d.pop("logs", UNSET))

        def _parse_units_consumed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        units_consumed = _parse_units_consumed(d.pop("unitsConsumed", UNSET))

        def _parse_before(data: object) -> None | SolanaAccountsDto | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                before_type_0 = SolanaAccountsDto.from_dict(data)

                return before_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SolanaAccountsDto | Unset, data)

        before = _parse_before(d.pop("before", UNSET))

        def _parse_after(data: object) -> list[SolanaAccountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                after_type_0 = []
                _after_type_0 = data
                for after_type_0_item_data in _after_type_0:
                    after_type_0_item = SolanaAccountDto.from_dict(after_type_0_item_data)

                    after_type_0.append(after_type_0_item)

                return after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SolanaAccountDto] | None | Unset, data)

        after = _parse_after(d.pop("after", UNSET))

        solana_simulation_dto = cls(
            slot=slot,
            success=success,
            err=err,
            logs=logs,
            units_consumed=units_consumed,
            before=before,
            after=after,
        )

        solana_simulation_dto.additional_properties = d
        return solana_simulation_dto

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
