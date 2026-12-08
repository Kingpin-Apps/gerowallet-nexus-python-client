from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_utxo_dto import AddressUtxoDto
    from ..models.asset_balance_dto import AssetBalanceDto


T = TypeVar("T", bound="AddressDto")


@_attrs_define
class AddressDto:
    """
    Attributes:
        address (str | Unset):
        stake_address (str | Unset):
        script_address (bool | Unset):
        address_type (str | Unset):
        balance (str | Unset):
        assets (list[AssetBalanceDto] | Unset):
        utxos (list[AddressUtxoDto] | Unset):
    """

    address: str | Unset = UNSET
    stake_address: str | Unset = UNSET
    script_address: bool | Unset = UNSET
    address_type: str | Unset = UNSET
    balance: str | Unset = UNSET
    assets: list[AssetBalanceDto] | Unset = UNSET
    utxos: list[AddressUtxoDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        stake_address = self.stake_address

        script_address = self.script_address

        address_type = self.address_type

        balance = self.balance

        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

        utxos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.utxos, Unset):
            utxos = []
            for utxos_item_data in self.utxos:
                utxos_item = utxos_item_data.to_dict()
                utxos.append(utxos_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if stake_address is not UNSET:
            field_dict["stakeAddress"] = stake_address
        if script_address is not UNSET:
            field_dict["scriptAddress"] = script_address
        if address_type is not UNSET:
            field_dict["addressType"] = address_type
        if balance is not UNSET:
            field_dict["balance"] = balance
        if assets is not UNSET:
            field_dict["assets"] = assets
        if utxos is not UNSET:
            field_dict["utxos"] = utxos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_utxo_dto import AddressUtxoDto
        from ..models.asset_balance_dto import AssetBalanceDto

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        stake_address = d.pop("stakeAddress", UNSET)

        script_address = d.pop("scriptAddress", UNSET)

        address_type = d.pop("addressType", UNSET)

        balance = d.pop("balance", UNSET)

        _assets = d.pop("assets", UNSET)
        assets: list[AssetBalanceDto] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = AssetBalanceDto.from_dict(assets_item_data)

                assets.append(assets_item)

        _utxos = d.pop("utxos", UNSET)
        utxos: list[AddressUtxoDto] | Unset = UNSET
        if _utxos is not UNSET:
            utxos = []
            for utxos_item_data in _utxos:
                utxos_item = AddressUtxoDto.from_dict(utxos_item_data)

                utxos.append(utxos_item)

        address_dto = cls(
            address=address,
            stake_address=stake_address,
            script_address=script_address,
            address_type=address_type,
            balance=balance,
            assets=assets,
            utxos=utxos,
        )

        address_dto.additional_properties = d
        return address_dto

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
