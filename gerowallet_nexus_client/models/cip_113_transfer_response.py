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
        module_id (str | Unset): The token's transfer-logic module: dummy or freeze-and-seize.
        transfer_logic_hash (str | Unset): The transfer_logic_script hash from the token's registry node, withdrawn for
            0.
        recipient_programmable_address (str | Unset): The programmable (PLB) address the tokens are paid to.
        recipient_owner (RecipientOwner | Unset):
        lovelace_to_recipient (str | Unset): Lovelace locked with the tokens at the recipient (min-UTxO), paid by the
            sender.
        change_programmable_address (str | Unset): The sender's PLB address that receives the remaining tokens; absent
            when the whole balance is sent.
        required_signers (list[str] | Unset): Key hashes the wallet must sign with (the owner of the spent programmable
            inputs).
        registry_node_ref (str | Unset): The registry node used, txHash#index; it is re-created whenever a neighbour
            registers.
        validity_start (int | Unset):
        ttl (int | Unset):
        sponsored_collateral_ref (str | Unset): txHash#index of the Nexus pool collateral when used; the wallet must get
            its cosign before submitting.
        tx_cbor (str | Unset):
        tx_hash (str | Unset):
        estimated_fee (str | Unset):
    """

    module_id: str | Unset = UNSET
    transfer_logic_hash: str | Unset = UNSET
    recipient_programmable_address: str | Unset = UNSET
    recipient_owner: RecipientOwner | Unset = UNSET
    lovelace_to_recipient: str | Unset = UNSET
    change_programmable_address: str | Unset = UNSET
    required_signers: list[str] | Unset = UNSET
    registry_node_ref: str | Unset = UNSET
    validity_start: int | Unset = UNSET
    ttl: int | Unset = UNSET
    sponsored_collateral_ref: str | Unset = UNSET
    tx_cbor: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    estimated_fee: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        module_id = self.module_id

        transfer_logic_hash = self.transfer_logic_hash

        recipient_programmable_address = self.recipient_programmable_address

        recipient_owner: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipient_owner, Unset):
            recipient_owner = self.recipient_owner.to_dict()

        lovelace_to_recipient = self.lovelace_to_recipient

        change_programmable_address = self.change_programmable_address

        required_signers: list[str] | Unset = UNSET
        if not isinstance(self.required_signers, Unset):
            required_signers = self.required_signers

        registry_node_ref = self.registry_node_ref

        validity_start = self.validity_start

        ttl = self.ttl

        sponsored_collateral_ref = self.sponsored_collateral_ref

        tx_cbor = self.tx_cbor

        tx_hash = self.tx_hash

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
        module_id = d.pop("moduleId", UNSET)

        transfer_logic_hash = d.pop("transferLogicHash", UNSET)

        recipient_programmable_address = d.pop("recipientProgrammableAddress", UNSET)

        _recipient_owner = d.pop("recipientOwner", UNSET)
        recipient_owner: RecipientOwner | Unset
        if isinstance(_recipient_owner, Unset):
            recipient_owner = UNSET
        else:
            recipient_owner = RecipientOwner.from_dict(_recipient_owner)

        lovelace_to_recipient = d.pop("lovelaceToRecipient", UNSET)

        change_programmable_address = d.pop("changeProgrammableAddress", UNSET)

        required_signers = cast(list[str], d.pop("requiredSigners", UNSET))

        registry_node_ref = d.pop("registryNodeRef", UNSET)

        validity_start = d.pop("validityStart", UNSET)

        ttl = d.pop("ttl", UNSET)

        sponsored_collateral_ref = d.pop("sponsoredCollateralRef", UNSET)

        tx_cbor = d.pop("tx_cbor", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        estimated_fee = d.pop("estimated_fee", UNSET)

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
