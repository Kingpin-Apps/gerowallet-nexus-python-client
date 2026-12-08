from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HandleDto")


@_attrs_define
class HandleDto:
    """Resolution of an ADA Handle to its current holder

    Attributes:
        handle (None | str | Unset): The handle, normalized: lowercase and without the leading dollar sign Example:
            charles.
        address (None | str | Unset): Address of the unspent output currently holding the handle token Example:
            addr1qxn76cvp3s8pnq0jzcrduh8jtnatm9hjk3g7gze8kfw8gzlshsg38lrquhlmrd44nxnyh4dwfypzl93s0c737skpcygq8psfu5.
        stake_address (None | str | Unset): Stake address of the holder. Null when the handle sits at an enterprise
            address, which has no stake credential. Example: stake1u8ctcygnl3swtla3k66enfjt6khyjq30jcc8u0glgtquzyqaths5q.
        policy_id (None | str | Unset): The ADA Handle minting policy Example:
            f0ff48bbb7bbe9d59a40f1ce90e9e9d0ff5002ec48f232b49ca0fb9a.
        asset_name_hex (None | str | Unset): On-chain asset name of the token that resolved, hex-encoded, including the
            CIP-68 user-token prefix when there is one Example: 636861726c6573.
        cip68 (bool | None | Unset): True when the resolved token is a CIP-68 user token (asset name prefixed 000de140),
            false for a legacy handle whose asset name is the bare UTF-8 bytes Example: False.
    """

    handle: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    policy_id: None | str | Unset = UNSET
    asset_name_hex: None | str | Unset = UNSET
    cip68: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        handle: None | str | Unset
        if isinstance(self.handle, Unset):
            handle = UNSET
        else:
            handle = self.handle

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        policy_id: None | str | Unset
        if isinstance(self.policy_id, Unset):
            policy_id = UNSET
        else:
            policy_id = self.policy_id

        asset_name_hex: None | str | Unset
        if isinstance(self.asset_name_hex, Unset):
            asset_name_hex = UNSET
        else:
            asset_name_hex = self.asset_name_hex

        cip68: bool | None | Unset
        if isinstance(self.cip68, Unset):
            cip68 = UNSET
        else:
            cip68 = self.cip68

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if handle is not UNSET:
            field_dict["handle"] = handle
        if address is not UNSET:
            field_dict["address"] = address
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if asset_name_hex is not UNSET:
            field_dict["assetNameHex"] = asset_name_hex
        if cip68 is not UNSET:
            field_dict["cip68"] = cip68

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_handle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        handle = _parse_handle(d.pop("handle", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stakeAddress", UNSET))

        def _parse_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        policy_id = _parse_policy_id(d.pop("policyId", UNSET))

        def _parse_asset_name_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_name_hex = _parse_asset_name_hex(d.pop("assetNameHex", UNSET))

        def _parse_cip68(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        cip68 = _parse_cip68(d.pop("cip68", UNSET))

        handle_dto = cls(
            handle=handle,
            address=address,
            stake_address=stake_address,
            policy_id=policy_id,
            asset_name_hex=asset_name_hex,
            cip68=cip68,
        )

        handle_dto.additional_properties = d
        return handle_dto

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
