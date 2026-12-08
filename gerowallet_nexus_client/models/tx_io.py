from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        payment_address (TxPaymentAddress | Unset):
        stake_address (str | Unset):
        tx_hash (str | Unset):
        tx_index (int | Unset):
        value (str | Unset):
        datum_hash (str | Unset):
        inline_datum (InlineDatum | Unset):
        reference_script (ReferenceScript | Unset): CIP-33 reference script carried by the UTxO, encoded identically
            whichever provider served it. `bytes` is the script exactly as the ledger hashes it, so blake2b-224(language tag
            || bytes) equals `hash`.
        assets (list[Asset] | Unset):
    """

    payment_address: TxPaymentAddress | Unset = UNSET
    stake_address: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    tx_index: int | Unset = UNSET
    value: str | Unset = UNSET
    datum_hash: str | Unset = UNSET
    inline_datum: InlineDatum | Unset = UNSET
    reference_script: ReferenceScript | Unset = UNSET
    assets: list[Asset] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payment_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_address, Unset):
            payment_address = self.payment_address.to_dict()

        stake_address = self.stake_address

        tx_hash = self.tx_hash

        tx_index = self.tx_index

        value = self.value

        datum_hash = self.datum_hash

        inline_datum: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inline_datum, Unset):
            inline_datum = self.inline_datum.to_dict()

        reference_script: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reference_script, Unset):
            reference_script = self.reference_script.to_dict()

        assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = []
            for assets_item_data in self.assets:
                assets_item = assets_item_data.to_dict()
                assets.append(assets_item)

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
        _payment_address = d.pop("payment_address", UNSET)
        payment_address: TxPaymentAddress | Unset
        if isinstance(_payment_address, Unset):
            payment_address = UNSET
        else:
            payment_address = TxPaymentAddress.from_dict(_payment_address)

        stake_address = d.pop("stake_address", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        tx_index = d.pop("txIndex", UNSET)

        value = d.pop("value", UNSET)

        datum_hash = d.pop("datum_hash", UNSET)

        _inline_datum = d.pop("inline_datum", UNSET)
        inline_datum: InlineDatum | Unset
        if isinstance(_inline_datum, Unset):
            inline_datum = UNSET
        else:
            inline_datum = InlineDatum.from_dict(_inline_datum)

        _reference_script = d.pop("reference_script", UNSET)
        reference_script: ReferenceScript | Unset
        if isinstance(_reference_script, Unset):
            reference_script = UNSET
        else:
            reference_script = ReferenceScript.from_dict(_reference_script)

        _assets = d.pop("assets", UNSET)
        assets: list[Asset] | Unset = UNSET
        if _assets is not UNSET:
            assets = []
            for assets_item_data in _assets:
                assets_item = Asset.from_dict(assets_item_data)

                assets.append(assets_item)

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
