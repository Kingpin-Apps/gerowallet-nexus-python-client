from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cip_113_transfer_request_network import Cip113TransferRequestNetwork
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tx_input_request import TxInputRequest
    from ..models.utxo_ref import UtxoRef


T = TypeVar("T", bound="Cip113TransferRequest")


@_attrs_define
class Cip113TransferRequest:
    """
    Attributes:
        unit (str): Policy id followed by the hex asset name of the CIP-113 token to send.
        quantity (str): Amount in base units.
        recipient_address (str): The recipient as typed: a base or enterprise address, or a programmable (PLB) address
            of this deployment.
        programmable_inputs (list[UtxoRef]): The wallet's own programmable UTxOs to spend. Re-read from chain; one owner
            credential.
        fee_inputs (list[TxInputRequest]): The wallet's own spendable UTxOs for the fee, the ADA that travels with the
            tokens and collateral. Only the references are used: each is re-read from chain.
        change_address (str):
        network (Cip113TransferRequestNetwork | Unset): Accepts either the value listed here (`CARDANO_MAINNET`) or its
            kebab-case alias (`cardano-mainnet`); matching is case-insensitive. Omit it and the network is taken from the
            API key. A value that disagrees with the key's own network returns 400 Network Mismatch.
        allow_sponsored_collateral (bool | None | Unset): Allow the Nexus collateral pool when no fee input is an ADA-
            only UTxO of 5 ADA or more. Defaults to true. A response with sponsoredCollateralRef needs POST
            /api/collateral/cosign before submit.
    """

    unit: str
    quantity: str
    recipient_address: str
    programmable_inputs: list[UtxoRef]
    fee_inputs: list[TxInputRequest]
    change_address: str
    network: Cip113TransferRequestNetwork | Unset = UNSET
    allow_sponsored_collateral: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit = self.unit

        quantity = self.quantity

        recipient_address = self.recipient_address

        programmable_inputs = []
        for programmable_inputs_item_data in self.programmable_inputs:
            programmable_inputs_item = programmable_inputs_item_data.to_dict()
            programmable_inputs.append(programmable_inputs_item)

        fee_inputs = []
        for fee_inputs_item_data in self.fee_inputs:
            fee_inputs_item = fee_inputs_item_data.to_dict()
            fee_inputs.append(fee_inputs_item)

        change_address = self.change_address

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.value

        allow_sponsored_collateral: bool | None | Unset
        if isinstance(self.allow_sponsored_collateral, Unset):
            allow_sponsored_collateral = UNSET
        else:
            allow_sponsored_collateral = self.allow_sponsored_collateral

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unit": unit,
                "quantity": quantity,
                "recipientAddress": recipient_address,
                "programmableInputs": programmable_inputs,
                "feeInputs": fee_inputs,
                "changeAddress": change_address,
            }
        )
        if network is not UNSET:
            field_dict["network"] = network
        if allow_sponsored_collateral is not UNSET:
            field_dict["allowSponsoredCollateral"] = allow_sponsored_collateral

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tx_input_request import TxInputRequest
        from ..models.utxo_ref import UtxoRef

        d = dict(src_dict)
        unit = d.pop("unit")

        quantity = d.pop("quantity")

        recipient_address = d.pop("recipientAddress")

        programmable_inputs = []
        _programmable_inputs = d.pop("programmableInputs")
        for programmable_inputs_item_data in _programmable_inputs:
            programmable_inputs_item = UtxoRef.from_dict(programmable_inputs_item_data)

            programmable_inputs.append(programmable_inputs_item)

        fee_inputs = []
        _fee_inputs = d.pop("feeInputs")
        for fee_inputs_item_data in _fee_inputs:
            fee_inputs_item = TxInputRequest.from_dict(fee_inputs_item_data)

            fee_inputs.append(fee_inputs_item)

        change_address = d.pop("changeAddress")

        _network = d.pop("network", UNSET)
        network: Cip113TransferRequestNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = Cip113TransferRequestNetwork(_network)

        def _parse_allow_sponsored_collateral(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_sponsored_collateral = _parse_allow_sponsored_collateral(d.pop("allowSponsoredCollateral", UNSET))

        cip_113_transfer_request = cls(
            unit=unit,
            quantity=quantity,
            recipient_address=recipient_address,
            programmable_inputs=programmable_inputs,
            fee_inputs=fee_inputs,
            change_address=change_address,
            network=network,
            allow_sponsored_collateral=allow_sponsored_collateral,
        )

        cip_113_transfer_request.additional_properties = d
        return cip_113_transfer_request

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
