from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_swap_token_ref import PartnerSwapTokenRef


T = TypeVar("T", bound="PartnerSwapEvent")


@_attrs_define
class PartnerSwapEvent:
    """One swap built through one of your keys. No fee, share or revenue field is ever present here.

    Attributes:
        swap_id (None | str | Unset): Identity for deduplication across polls: the transaction hash. Null while the swap
            is only BUILT. Keep the latest row per swapId.
        tx_hash (None | str | Unset): Transaction hash, null until the wallet submitted.
        status (None | str | Unset): BUILT, SUBMITTED, CONFIRMED, FAILED or EXPIRED. Example: CONFIRMED.
        created_at (datetime.datetime | None | Unset): When the transaction was built.
        updated_at (datetime.datetime | None | Unset): The last status change. Poll with updatedSince set to the newest
            value you have seen.
        confirmed_at (datetime.datetime | None | Unset): Set once the status is CONFIRMED.
        dex (None | str | Unset): The venue the swap was routed to. Example: MINSWAP_V2.
        token_in (None | PartnerSwapTokenRef | Unset):
        token_out (None | PartnerSwapTokenRef | Unset):
        amount_in (None | str | Unset): Input amount as an integer string in tokenIn's base units (lovelace for ADA).
            Example: 250000000.
        key_prefix (None | str | Unset): Which of your keys built the swap. Example: nxs_uSU6Eiod.
    """

    swap_id: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    confirmed_at: datetime.datetime | None | Unset = UNSET
    dex: None | str | Unset = UNSET
    token_in: None | PartnerSwapTokenRef | Unset = UNSET
    token_out: None | PartnerSwapTokenRef | Unset = UNSET
    amount_in: None | str | Unset = UNSET
    key_prefix: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_swap_token_ref import PartnerSwapTokenRef

        swap_id: None | str | Unset
        if isinstance(self.swap_id, Unset):
            swap_id = UNSET
        else:
            swap_id = self.swap_id

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        confirmed_at: None | str | Unset
        if isinstance(self.confirmed_at, Unset):
            confirmed_at = UNSET
        elif isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        dex: None | str | Unset
        if isinstance(self.dex, Unset):
            dex = UNSET
        else:
            dex = self.dex

        token_in: dict[str, Any] | None | Unset
        if isinstance(self.token_in, Unset):
            token_in = UNSET
        elif isinstance(self.token_in, PartnerSwapTokenRef):
            token_in = self.token_in.to_dict()
        else:
            token_in = self.token_in

        token_out: dict[str, Any] | None | Unset
        if isinstance(self.token_out, Unset):
            token_out = UNSET
        elif isinstance(self.token_out, PartnerSwapTokenRef):
            token_out = self.token_out.to_dict()
        else:
            token_out = self.token_out

        amount_in: None | str | Unset
        if isinstance(self.amount_in, Unset):
            amount_in = UNSET
        else:
            amount_in = self.amount_in

        key_prefix: None | str | Unset
        if isinstance(self.key_prefix, Unset):
            key_prefix = UNSET
        else:
            key_prefix = self.key_prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if swap_id is not UNSET:
            field_dict["swapId"] = swap_id
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if confirmed_at is not UNSET:
            field_dict["confirmedAt"] = confirmed_at
        if dex is not UNSET:
            field_dict["dex"] = dex
        if token_in is not UNSET:
            field_dict["tokenIn"] = token_in
        if token_out is not UNSET:
            field_dict["tokenOut"] = token_out
        if amount_in is not UNSET:
            field_dict["amountIn"] = amount_in
        if key_prefix is not UNSET:
            field_dict["keyPrefix"] = key_prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_swap_token_ref import PartnerSwapTokenRef

        d = dict(src_dict)

        def _parse_swap_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        swap_id = _parse_swap_id(d.pop("swapId", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        def _parse_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)

                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmedAt", UNSET))

        def _parse_dex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dex = _parse_dex(d.pop("dex", UNSET))

        def _parse_token_in(data: object) -> None | PartnerSwapTokenRef | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                token_in_type_0 = PartnerSwapTokenRef.from_dict(data)

                return token_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSwapTokenRef | Unset, data)

        token_in = _parse_token_in(d.pop("tokenIn", UNSET))

        def _parse_token_out(data: object) -> None | PartnerSwapTokenRef | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                token_out_type_0 = PartnerSwapTokenRef.from_dict(data)

                return token_out_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSwapTokenRef | Unset, data)

        token_out = _parse_token_out(d.pop("tokenOut", UNSET))

        def _parse_amount_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_in = _parse_amount_in(d.pop("amountIn", UNSET))

        def _parse_key_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_prefix = _parse_key_prefix(d.pop("keyPrefix", UNSET))

        partner_swap_event = cls(
            swap_id=swap_id,
            tx_hash=tx_hash,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            confirmed_at=confirmed_at,
            dex=dex,
            token_in=token_in,
            token_out=token_out,
            amount_in=amount_in,
            key_prefix=key_prefix,
        )

        partner_swap_event.additional_properties = d
        return partner_swap_event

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
