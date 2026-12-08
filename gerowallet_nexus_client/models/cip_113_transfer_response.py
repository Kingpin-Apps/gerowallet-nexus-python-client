from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recipient_owner import RecipientOwner


T = TypeVar("T", bound="Cip113TransferResponse")


@_attrs_define
class Cip113TransferResponse:
    """
    Attributes:
        module_id (None | str | Unset): The token's transfer-logic module: dummy or freeze-and-seize.
        transfer_logic_hash (None | str | Unset): The transfer_logic_script hash from the token's registry node,
            withdrawn for 0.
        recipient_programmable_address (None | str | Unset): The programmable (PLB) address the tokens are paid to.
        recipient_owner (None | RecipientOwner | Unset):
        lovelace_to_recipient (None | str | Unset): Lovelace locked with the tokens at the recipient (min-UTxO), paid by
            the sender.
        change_programmable_address (None | str | Unset): The sender's PLB address that receives the remaining tokens;
            absent when the whole balance is sent.
        required_signers (list[str] | None | Unset): Key hashes the wallet must sign with (the owner of the spent
            programmable inputs).
        registry_node_ref (None | str | Unset): The registry node used, txHash#index; it is re-created whenever a
            neighbour registers.
        validity_start (int | None | Unset):
        ttl (int | None | Unset):
        sponsored_collateral_ref (None | str | Unset): txHash#index of the Nexus pool collateral when used; the wallet
            must get its cosign before submitting.
        tx_cbor (None | str | Unset):
        tx_hash (None | str | Unset):
        estimated_fee (None | str | Unset):
    """

    module_id: None | str | Unset = UNSET
    transfer_logic_hash: None | str | Unset = UNSET
    recipient_programmable_address: None | str | Unset = UNSET
    recipient_owner: None | RecipientOwner | Unset = UNSET
    lovelace_to_recipient: None | str | Unset = UNSET
    change_programmable_address: None | str | Unset = UNSET
    required_signers: list[str] | None | Unset = UNSET
    registry_node_ref: None | str | Unset = UNSET
    validity_start: int | None | Unset = UNSET
    ttl: int | None | Unset = UNSET
    sponsored_collateral_ref: None | str | Unset = UNSET
    tx_cbor: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    estimated_fee: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.recipient_owner import RecipientOwner

        module_id: None | str | Unset
        if isinstance(self.module_id, Unset):
            module_id = UNSET
        else:
            module_id = self.module_id

        transfer_logic_hash: None | str | Unset
        if isinstance(self.transfer_logic_hash, Unset):
            transfer_logic_hash = UNSET
        else:
            transfer_logic_hash = self.transfer_logic_hash

        recipient_programmable_address: None | str | Unset
        if isinstance(self.recipient_programmable_address, Unset):
            recipient_programmable_address = UNSET
        else:
            recipient_programmable_address = self.recipient_programmable_address

        recipient_owner: dict[str, Any] | None | Unset
        if isinstance(self.recipient_owner, Unset):
            recipient_owner = UNSET
        elif isinstance(self.recipient_owner, RecipientOwner):
            recipient_owner = self.recipient_owner.to_dict()
        else:
            recipient_owner = self.recipient_owner

        lovelace_to_recipient: None | str | Unset
        if isinstance(self.lovelace_to_recipient, Unset):
            lovelace_to_recipient = UNSET
        else:
            lovelace_to_recipient = self.lovelace_to_recipient

        change_programmable_address: None | str | Unset
        if isinstance(self.change_programmable_address, Unset):
            change_programmable_address = UNSET
        else:
            change_programmable_address = self.change_programmable_address

        required_signers: list[str] | None | Unset
        if isinstance(self.required_signers, Unset):
            required_signers = UNSET
        elif isinstance(self.required_signers, list):
            required_signers = self.required_signers

        else:
            required_signers = self.required_signers

        registry_node_ref: None | str | Unset
        if isinstance(self.registry_node_ref, Unset):
            registry_node_ref = UNSET
        else:
            registry_node_ref = self.registry_node_ref

        validity_start: int | None | Unset
        if isinstance(self.validity_start, Unset):
            validity_start = UNSET
        else:
            validity_start = self.validity_start

        ttl: int | None | Unset
        if isinstance(self.ttl, Unset):
            ttl = UNSET
        else:
            ttl = self.ttl

        sponsored_collateral_ref: None | str | Unset
        if isinstance(self.sponsored_collateral_ref, Unset):
            sponsored_collateral_ref = UNSET
        else:
            sponsored_collateral_ref = self.sponsored_collateral_ref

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

        estimated_fee: None | str | Unset
        if isinstance(self.estimated_fee, Unset):
            estimated_fee = UNSET
        else:
            estimated_fee = self.estimated_fee

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if module_id is not UNSET:
            field_dict["moduleId"] = module_id
        if transfer_logic_hash is not UNSET:
            field_dict["transferLogicHash"] = transfer_logic_hash
        if recipient_programmable_address is not UNSET:
            field_dict["recipientProgrammableAddress"] = recipient_programmable_address
        if recipient_owner is not UNSET:
            field_dict["recipientOwner"] = recipient_owner
        if lovelace_to_recipient is not UNSET:
            field_dict["lovelaceToRecipient"] = lovelace_to_recipient
        if change_programmable_address is not UNSET:
            field_dict["changeProgrammableAddress"] = change_programmable_address
        if required_signers is not UNSET:
            field_dict["requiredSigners"] = required_signers
        if registry_node_ref is not UNSET:
            field_dict["registryNodeRef"] = registry_node_ref
        if validity_start is not UNSET:
            field_dict["validityStart"] = validity_start
        if ttl is not UNSET:
            field_dict["ttl"] = ttl
        if sponsored_collateral_ref is not UNSET:
            field_dict["sponsoredCollateralRef"] = sponsored_collateral_ref
        if tx_cbor is not UNSET:
            field_dict["tx_cbor"] = tx_cbor
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if estimated_fee is not UNSET:
            field_dict["estimated_fee"] = estimated_fee

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recipient_owner import RecipientOwner

        d = dict(src_dict)

        def _parse_module_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        module_id = _parse_module_id(d.pop("moduleId", UNSET))

        def _parse_transfer_logic_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transfer_logic_hash = _parse_transfer_logic_hash(d.pop("transferLogicHash", UNSET))

        def _parse_recipient_programmable_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipient_programmable_address = _parse_recipient_programmable_address(
            d.pop("recipientProgrammableAddress", UNSET)
        )

        def _parse_recipient_owner(data: object) -> None | RecipientOwner | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recipient_owner_type_0 = RecipientOwner.from_dict(data)

                return recipient_owner_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecipientOwner | Unset, data)

        recipient_owner = _parse_recipient_owner(d.pop("recipientOwner", UNSET))

        def _parse_lovelace_to_recipient(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lovelace_to_recipient = _parse_lovelace_to_recipient(d.pop("lovelaceToRecipient", UNSET))

        def _parse_change_programmable_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_programmable_address = _parse_change_programmable_address(d.pop("changeProgrammableAddress", UNSET))

        def _parse_required_signers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                required_signers_type_0 = cast(list[str], data)

                return required_signers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        required_signers = _parse_required_signers(d.pop("requiredSigners", UNSET))

        def _parse_registry_node_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        registry_node_ref = _parse_registry_node_ref(d.pop("registryNodeRef", UNSET))

        def _parse_validity_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validity_start = _parse_validity_start(d.pop("validityStart", UNSET))

        def _parse_ttl(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl = _parse_ttl(d.pop("ttl", UNSET))

        def _parse_sponsored_collateral_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sponsored_collateral_ref = _parse_sponsored_collateral_ref(d.pop("sponsoredCollateralRef", UNSET))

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

        def _parse_estimated_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_fee = _parse_estimated_fee(d.pop("estimated_fee", UNSET))

        cip_113_transfer_response = cls(
            module_id=module_id,
            transfer_logic_hash=transfer_logic_hash,
            recipient_programmable_address=recipient_programmable_address,
            recipient_owner=recipient_owner,
            lovelace_to_recipient=lovelace_to_recipient,
            change_programmable_address=change_programmable_address,
            required_signers=required_signers,
            registry_node_ref=registry_node_ref,
            validity_start=validity_start,
            ttl=ttl,
            sponsored_collateral_ref=sponsored_collateral_ref,
            tx_cbor=tx_cbor,
            tx_hash=tx_hash,
            estimated_fee=estimated_fee,
        )

        cip_113_transfer_response.additional_properties = d
        return cip_113_transfer_response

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
