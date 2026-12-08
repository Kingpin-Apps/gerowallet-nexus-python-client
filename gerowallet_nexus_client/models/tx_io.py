from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset import Asset
    from ..models.inline_datum import InlineDatum
    from ..models.reference_script import ReferenceScript
    from ..models.tx_payment_address import TxPaymentAddress


T = TypeVar("T", bound="TxIO")


@_attrs_define
class TxIO:
    """
    Attributes:
        payment_address (None | TxPaymentAddress | Unset):
        stake_address (None | str | Unset):
        tx_hash (None | str | Unset):
        tx_index (int | None | Unset):
        value (None | str | Unset):
        datum_hash (None | str | Unset):
        inline_datum (InlineDatum | None | Unset):
        reference_script (None | ReferenceScript | Unset):
        assets (list[Asset] | None | Unset):
    """

    payment_address: None | TxPaymentAddress | Unset = UNSET
    stake_address: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    tx_index: int | None | Unset = UNSET
    value: None | str | Unset = UNSET
    datum_hash: None | str | Unset = UNSET
    inline_datum: InlineDatum | None | Unset = UNSET
    reference_script: None | ReferenceScript | Unset = UNSET
    assets: list[Asset] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.inline_datum import InlineDatum
        from ..models.reference_script import ReferenceScript
        from ..models.tx_payment_address import TxPaymentAddress

        payment_address: dict[str, Any] | None | Unset
        if isinstance(self.payment_address, Unset):
            payment_address = UNSET
        elif isinstance(self.payment_address, TxPaymentAddress):
            payment_address = self.payment_address.to_dict()
        else:
            payment_address = self.payment_address

        stake_address: None | str | Unset
        if isinstance(self.stake_address, Unset):
            stake_address = UNSET
        else:
            stake_address = self.stake_address

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        tx_index: int | None | Unset
        if isinstance(self.tx_index, Unset):
            tx_index = UNSET
        else:
            tx_index = self.tx_index

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        datum_hash: None | str | Unset
        if isinstance(self.datum_hash, Unset):
            datum_hash = UNSET
        else:
            datum_hash = self.datum_hash

        inline_datum: dict[str, Any] | None | Unset
        if isinstance(self.inline_datum, Unset):
            inline_datum = UNSET
        elif isinstance(self.inline_datum, InlineDatum):
            inline_datum = self.inline_datum.to_dict()
        else:
            inline_datum = self.inline_datum

        reference_script: dict[str, Any] | None | Unset
        if isinstance(self.reference_script, Unset):
            reference_script = UNSET
        elif isinstance(self.reference_script, ReferenceScript):
            reference_script = self.reference_script.to_dict()
        else:
            reference_script = self.reference_script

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if payment_address is not UNSET:
            field_dict["payment_address"] = payment_address
        if stake_address is not UNSET:
            field_dict["stake_address"] = stake_address
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if tx_index is not UNSET:
            field_dict["txIndex"] = tx_index
        if value is not UNSET:
            field_dict["value"] = value
        if datum_hash is not UNSET:
            field_dict["datum_hash"] = datum_hash
        if inline_datum is not UNSET:
            field_dict["inline_datum"] = inline_datum
        if reference_script is not UNSET:
            field_dict["reference_script"] = reference_script
        if assets is not UNSET:
            field_dict["assets"] = assets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset import Asset
        from ..models.inline_datum import InlineDatum
        from ..models.reference_script import ReferenceScript
        from ..models.tx_payment_address import TxPaymentAddress

        d = dict(src_dict)

        def _parse_payment_address(data: object) -> None | TxPaymentAddress | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_address_type_0 = TxPaymentAddress.from_dict(data)

                return payment_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TxPaymentAddress | Unset, data)

        payment_address = _parse_payment_address(d.pop("payment_address", UNSET))

        def _parse_stake_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stake_address = _parse_stake_address(d.pop("stake_address", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_tx_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_index = _parse_tx_index(d.pop("txIndex", UNSET))

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_datum_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datum_hash = _parse_datum_hash(d.pop("datum_hash", UNSET))

        def _parse_inline_datum(data: object) -> InlineDatum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inline_datum_type_0 = InlineDatum.from_dict(data)

                return inline_datum_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InlineDatum | None | Unset, data)

        inline_datum = _parse_inline_datum(d.pop("inline_datum", UNSET))

        def _parse_reference_script(data: object) -> None | ReferenceScript | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reference_script_type_0 = ReferenceScript.from_dict(data)

                return reference_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReferenceScript | Unset, data)

        reference_script = _parse_reference_script(d.pop("reference_script", UNSET))

        def _parse_assets(data: object) -> list[Asset] | None | Unset:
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
                    assets_type_0_item = Asset.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Asset] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        tx_io = cls(
            payment_address=payment_address,
            stake_address=stake_address,
            tx_hash=tx_hash,
            tx_index=tx_index,
            value=value,
            datum_hash=datum_hash,
            inline_datum=inline_datum,
            reference_script=reference_script,
            assets=assets,
        )

        tx_io.additional_properties = d
        return tx_io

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
