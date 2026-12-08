from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        swap_id (str | Unset): Identity for deduplication across polls: the transaction hash. Null while the swap is
            only BUILT. Keep the latest row per swapId.
        tx_hash (str | Unset): Transaction hash, null until the wallet submitted.
        status (str | Unset): BUILT, SUBMITTED, CONFIRMED, FAILED or EXPIRED. Example: CONFIRMED.
        created_at (datetime.datetime | Unset): When the transaction was built.
        updated_at (datetime.datetime | Unset): The last status change. Poll with updatedSince set to the newest value
            you have seen.
        confirmed_at (datetime.datetime | Unset): Set once the status is CONFIRMED.
        dex (str | Unset): The venue the swap was routed to. Example: MINSWAP_V2.
        token_in (PartnerSwapTokenRef | Unset): One side of a swap: the token unit, plus its ticker and name when the
            token registry knows them.
        token_out (PartnerSwapTokenRef | Unset): One side of a swap: the token unit, plus its ticker and name when the
            token registry knows them.
        amount_in (str | Unset): Input amount as an integer string in tokenIn's base units (lovelace for ADA). Example:
            250000000.
        key_prefix (str | Unset): Which of your keys built the swap. Example: nxs_uSU6Eiod.
    """

    swap_id: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    status: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    confirmed_at: datetime.datetime | Unset = UNSET
    dex: str | Unset = UNSET
    token_in: PartnerSwapTokenRef | Unset = UNSET
    token_out: PartnerSwapTokenRef | Unset = UNSET
    amount_in: str | Unset = UNSET
    key_prefix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        swap_id = self.swap_id

        tx_hash = self.tx_hash

        status = self.status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        confirmed_at: str | Unset = UNSET
        if not isinstance(self.confirmed_at, Unset):
            confirmed_at = self.confirmed_at.isoformat()

        dex = self.dex

        token_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.token_in, Unset):
            token_in = self.token_in.to_dict()

        token_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.token_out, Unset):
            token_out = self.token_out.to_dict()

        amount_in = self.amount_in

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
        swap_id = d.pop("swapId", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        status = d.pop("status", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        _confirmed_at = d.pop("confirmedAt", UNSET)
        confirmed_at: datetime.datetime | Unset
        if isinstance(_confirmed_at, Unset):
            confirmed_at = UNSET
        else:
            confirmed_at = datetime.datetime.fromisoformat(_confirmed_at)

        dex = d.pop("dex", UNSET)

        _token_in = d.pop("tokenIn", UNSET)
        token_in: PartnerSwapTokenRef | Unset
        if isinstance(_token_in, Unset):
            token_in = UNSET
        else:
            token_in = PartnerSwapTokenRef.from_dict(_token_in)

        _token_out = d.pop("tokenOut", UNSET)
        token_out: PartnerSwapTokenRef | Unset
        if isinstance(_token_out, Unset):
            token_out = UNSET
        else:
            token_out = PartnerSwapTokenRef.from_dict(_token_out)

        amount_in = d.pop("amountIn", UNSET)

        key_prefix = d.pop("keyPrefix", UNSET)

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
