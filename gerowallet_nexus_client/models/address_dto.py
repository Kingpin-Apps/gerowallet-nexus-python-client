from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        address (None | str | Unset):
        stake_address (None | str | Unset):
        script_address (bool | None | Unset):
        address_type (None | str | Unset):
        balance (None | str | Unset):
        assets (list[AssetBalanceDto] | None | Unset):
        utxos (list[AddressUtxoDto] | None | Unset):
    """

    address: None | str | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    script_address: bool | None | Unset = UNSET
    address_type: None | str | Unset = UNSET
    balance: None | str | Unset = UNSET
    assets: list[AssetBalanceDto] | None | Unset = UNSET
    utxos: list[AddressUtxoDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        script_address: bool | None | Unset
        if isinstance(self.script_address, Unset):
            script_address = UNSET
        else:
            script_address = self.script_address

        address_type: None | str | Unset
        if isinstance(self.address_type, Unset):
            address_type = UNSET
        else:
            address_type = self.address_type

        balance: None | str | Unset
        if isinstance(self.balance, Unset):
            balance = UNSET
        else:
            balance = self.balance

        assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets, Unset):
            assets = UNSET
        elif isinstance(self.assets, list):
            assets = []
            for assets_type_0_item_data in self.assets:
                assets_type_0_item = assets_type_0_item_data.to_dict()
                assets.append(assets_type_0_item)

        else:
            assets = self.assets

        utxos: list[dict[str, Any]] | None | Unset
        if isinstance(self.utxos, Unset):
            utxos = UNSET
        elif isinstance(self.utxos, list):
            utxos = []
            for utxos_type_0_item_data in self.utxos:
                utxos_type_0_item = utxos_type_0_item_data.to_dict()
                utxos.append(utxos_type_0_item)

        else:
            utxos = self.utxos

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

        def _parse_script_address(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        script_address = _parse_script_address(d.pop("scriptAddress", UNSET))

        def _parse_address_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_type = _parse_address_type(d.pop("addressType", UNSET))

        def _parse_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        balance = _parse_balance(d.pop("balance", UNSET))

        def _parse_assets(data: object) -> list[AssetBalanceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_type_0 = []
                _assets_type_0 = data
                for assets_type_0_item_data in _assets_type_0:
                    assets_type_0_item = AssetBalanceDto.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AssetBalanceDto] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        def _parse_utxos(data: object) -> list[AddressUtxoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                utxos_type_0 = []
                _utxos_type_0 = data
                for utxos_type_0_item_data in _utxos_type_0:
                    utxos_type_0_item = AddressUtxoDto.from_dict(utxos_type_0_item_data)

                    utxos_type_0.append(utxos_type_0_item)

                return utxos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AddressUtxoDto] | None | Unset, data)

        utxos = _parse_utxos(d.pop("utxos", UNSET))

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
