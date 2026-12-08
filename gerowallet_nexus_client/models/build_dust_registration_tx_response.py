from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mint_asset import MintAsset


T = TypeVar("T", bound="BuildDustRegistrationTxResponse")


@_attrs_define
class BuildDustRegistrationTxResponse:
    """
    Attributes:
        status (str | Unset):
        tx_cbor (str | Unset):
        tx_hash (str | Unset):
        validator_address (str | Unset):
        validator_script_hash (str | Unset):
        datum_cbor (str | Unset):
        redeemer_cbor (str | Unset):
        mint_asset (MintAsset | Unset):
        note (str | Unset):
        sponsored_collateral_ref (str | Unset):
    """

    status: str | Unset = UNSET
    tx_cbor: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    validator_address: str | Unset = UNSET
    validator_script_hash: str | Unset = UNSET
    datum_cbor: str | Unset = UNSET
    redeemer_cbor: str | Unset = UNSET
    mint_asset: MintAsset | Unset = UNSET
    note: str | Unset = UNSET
    sponsored_collateral_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        tx_cbor = self.tx_cbor

        tx_hash = self.tx_hash

        validator_address = self.validator_address

        validator_script_hash = self.validator_script_hash

        datum_cbor = self.datum_cbor

        redeemer_cbor = self.redeemer_cbor

        mint_asset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mint_asset, Unset):
            mint_asset = self.mint_asset.to_dict()

        note = self.note

        sponsored_collateral_ref = self.sponsored_collateral_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if tx_cbor is not UNSET:
            field_dict["tx_cbor"] = tx_cbor
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if validator_address is not UNSET:
            field_dict["validator_address"] = validator_address
        if validator_script_hash is not UNSET:
            field_dict["validator_script_hash"] = validator_script_hash
        if datum_cbor is not UNSET:
            field_dict["datum_cbor"] = datum_cbor
        if redeemer_cbor is not UNSET:
            field_dict["redeemer_cbor"] = redeemer_cbor
        if mint_asset is not UNSET:
            field_dict["mint_asset"] = mint_asset
        if note is not UNSET:
            field_dict["note"] = note
        if sponsored_collateral_ref is not UNSET:
            field_dict["sponsored_collateral_ref"] = sponsored_collateral_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mint_asset import MintAsset

        d = dict(src_dict)
        status = d.pop("status", UNSET)

        tx_cbor = d.pop("tx_cbor", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        validator_address = d.pop("validator_address", UNSET)

        validator_script_hash = d.pop("validator_script_hash", UNSET)

        datum_cbor = d.pop("datum_cbor", UNSET)

        redeemer_cbor = d.pop("redeemer_cbor", UNSET)

        _mint_asset = d.pop("mint_asset", UNSET)
        mint_asset: MintAsset | Unset
        if isinstance(_mint_asset, Unset):
            mint_asset = UNSET
        else:
            mint_asset = MintAsset.from_dict(_mint_asset)

        note = d.pop("note", UNSET)

        sponsored_collateral_ref = d.pop("sponsored_collateral_ref", UNSET)

        build_dust_registration_tx_response = cls(
            status=status,
            tx_cbor=tx_cbor,
            tx_hash=tx_hash,
            validator_address=validator_address,
            validator_script_hash=validator_script_hash,
            datum_cbor=datum_cbor,
            redeemer_cbor=redeemer_cbor,
            mint_asset=mint_asset,
            note=note,
            sponsored_collateral_ref=sponsored_collateral_ref,
        )

        build_dust_registration_tx_response.additional_properties = d
        return build_dust_registration_tx_response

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
