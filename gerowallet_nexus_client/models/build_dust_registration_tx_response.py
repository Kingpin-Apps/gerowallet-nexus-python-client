from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        status (None | str | Unset):
        tx_cbor (None | str | Unset):
        tx_hash (None | str | Unset):
        validator_address (None | str | Unset):
        validator_script_hash (None | str | Unset):
        datum_cbor (None | str | Unset):
        redeemer_cbor (None | str | Unset):
        mint_asset (MintAsset | None | Unset):
        note (None | str | Unset):
        sponsored_collateral_ref (None | str | Unset):
    """

    status: None | str | Unset = UNSET
    tx_cbor: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    validator_address: None | str | Unset = UNSET
    validator_script_hash: None | str | Unset = UNSET
    datum_cbor: None | str | Unset = UNSET
    redeemer_cbor: None | str | Unset = UNSET
    mint_asset: MintAsset | None | Unset = UNSET
    note: None | str | Unset = UNSET
    sponsored_collateral_ref: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mint_asset import MintAsset

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        tx_cbor: None | str | Unset
        if isinstance(self.tx_cbor, Unset):
            tx_cbor = UNSET
        else:
            tx_cbor = self.tx_cbor

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        validator_address: None | str | Unset
        if isinstance(self.validator_address, Unset):
            validator_address = UNSET
        else:
            validator_address = self.validator_address

        validator_script_hash: None | str | Unset
        if isinstance(self.validator_script_hash, Unset):
            validator_script_hash = UNSET
        else:
            validator_script_hash = self.validator_script_hash

        datum_cbor: None | str | Unset
        if isinstance(self.datum_cbor, Unset):
            datum_cbor = UNSET
        else:
            datum_cbor = self.datum_cbor

        redeemer_cbor: None | str | Unset
        if isinstance(self.redeemer_cbor, Unset):
            redeemer_cbor = UNSET
        else:
            redeemer_cbor = self.redeemer_cbor

        mint_asset: dict[str, Any] | None | Unset
        if isinstance(self.mint_asset, Unset):
            mint_asset = UNSET
        elif isinstance(self.mint_asset, MintAsset):
            mint_asset = self.mint_asset.to_dict()
        else:
            mint_asset = self.mint_asset

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        sponsored_collateral_ref: None | str | Unset
        if isinstance(self.sponsored_collateral_ref, Unset):
            sponsored_collateral_ref = UNSET
        else:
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

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_tx_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_cbor = _parse_tx_cbor(d.pop("tx_cbor", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("tx_hash", UNSET))

        def _parse_validator_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validator_address = _parse_validator_address(d.pop("validator_address", UNSET))

        def _parse_validator_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validator_script_hash = _parse_validator_script_hash(d.pop("validator_script_hash", UNSET))

        def _parse_datum_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datum_cbor = _parse_datum_cbor(d.pop("datum_cbor", UNSET))

        def _parse_redeemer_cbor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        redeemer_cbor = _parse_redeemer_cbor(d.pop("redeemer_cbor", UNSET))

        def _parse_mint_asset(data: object) -> MintAsset | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                mint_asset_type_0 = MintAsset.from_dict(data)

                return mint_asset_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MintAsset | None | Unset, data)

        mint_asset = _parse_mint_asset(d.pop("mint_asset", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_sponsored_collateral_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sponsored_collateral_ref = _parse_sponsored_collateral_ref(d.pop("sponsored_collateral_ref", UNSET))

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
