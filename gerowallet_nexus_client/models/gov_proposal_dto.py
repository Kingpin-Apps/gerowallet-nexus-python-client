from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GovProposalDto")


@_attrs_define
class GovProposalDto:
    """
    Attributes:
        gov_action_id (None | str | Unset):
        gov_action_id_cip_129 (None | str | Unset):
        tx_hash (None | str | Unset):
        index (int | None | Unset):
        slot (int | None | Unset):
        type_ (None | str | Unset):
        status (None | str | Unset):
        deposit (int | None | Unset):
        return_address (None | str | Unset):
        anchor_url (None | str | Unset):
        anchor_hash (None | str | Unset):
        title (None | str | Unset):
        submitted_epoch (int | None | Unset):
        expires_epoch (int | None | Unset):
    """

    gov_action_id: None | str | Unset = UNSET
    gov_action_id_cip_129: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    index: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    type_: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    deposit: int | None | Unset = UNSET
    return_address: None | str | Unset = UNSET
    anchor_url: None | str | Unset = UNSET
    anchor_hash: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    submitted_epoch: int | None | Unset = UNSET
    expires_epoch: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gov_action_id: None | str | Unset
        if isinstance(self.gov_action_id, Unset):
            gov_action_id = UNSET
        else:
            gov_action_id = self.gov_action_id

        gov_action_id_cip_129: None | str | Unset
        if isinstance(self.gov_action_id_cip_129, Unset):
            gov_action_id_cip_129 = UNSET
        else:
            gov_action_id_cip_129 = self.gov_action_id_cip_129

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        index: int | None | Unset
        if isinstance(self.index, Unset):
            index = UNSET
        else:
            index = self.index

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        deposit: int | None | Unset
        if isinstance(self.deposit, Unset):
            deposit = UNSET
        else:
            deposit = self.deposit

        return_address: None | str | Unset
        if isinstance(self.return_address, Unset):
            return_address = UNSET
        else:
            return_address = self.return_address

        anchor_url: None | str | Unset
        if isinstance(self.anchor_url, Unset):
            anchor_url = UNSET
        else:
            anchor_url = self.anchor_url

        anchor_hash: None | str | Unset
        if isinstance(self.anchor_hash, Unset):
            anchor_hash = UNSET
        else:
            anchor_hash = self.anchor_hash

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        submitted_epoch: int | None | Unset
        if isinstance(self.submitted_epoch, Unset):
            submitted_epoch = UNSET
        else:
            submitted_epoch = self.submitted_epoch

        expires_epoch: int | None | Unset
        if isinstance(self.expires_epoch, Unset):
            expires_epoch = UNSET
        else:
            expires_epoch = self.expires_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gov_action_id is not UNSET:
            field_dict["govActionId"] = gov_action_id
        if gov_action_id_cip_129 is not UNSET:
            field_dict["govActionIdCip129"] = gov_action_id_cip_129
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if index is not UNSET:
            field_dict["index"] = index
        if slot is not UNSET:
            field_dict["slot"] = slot
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if return_address is not UNSET:
            field_dict["returnAddress"] = return_address
        if anchor_url is not UNSET:
            field_dict["anchorUrl"] = anchor_url
        if anchor_hash is not UNSET:
            field_dict["anchorHash"] = anchor_hash
        if title is not UNSET:
            field_dict["title"] = title
        if submitted_epoch is not UNSET:
            field_dict["submittedEpoch"] = submitted_epoch
        if expires_epoch is not UNSET:
            field_dict["expiresEpoch"] = expires_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_gov_action_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gov_action_id = _parse_gov_action_id(d.pop("govActionId", UNSET))

        def _parse_gov_action_id_cip_129(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gov_action_id_cip_129 = _parse_gov_action_id_cip_129(d.pop("govActionIdCip129", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        index = _parse_index(d.pop("index", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_deposit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deposit = _parse_deposit(d.pop("deposit", UNSET))

        def _parse_return_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_address = _parse_return_address(d.pop("returnAddress", UNSET))

        def _parse_anchor_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anchor_url = _parse_anchor_url(d.pop("anchorUrl", UNSET))

        def _parse_anchor_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anchor_hash = _parse_anchor_hash(d.pop("anchorHash", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_submitted_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        submitted_epoch = _parse_submitted_epoch(d.pop("submittedEpoch", UNSET))

        def _parse_expires_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expires_epoch = _parse_expires_epoch(d.pop("expiresEpoch", UNSET))

        gov_proposal_dto = cls(
            gov_action_id=gov_action_id,
            gov_action_id_cip_129=gov_action_id_cip_129,
            tx_hash=tx_hash,
            index=index,
            slot=slot,
            type_=type_,
            status=status,
            deposit=deposit,
            return_address=return_address,
            anchor_url=anchor_url,
            anchor_hash=anchor_hash,
            title=title,
            submitted_epoch=submitted_epoch,
            expires_epoch=expires_epoch,
        )

        gov_proposal_dto.additional_properties = d
        return gov_proposal_dto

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
