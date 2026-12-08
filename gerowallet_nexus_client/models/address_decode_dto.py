from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.address_decode_dto_era import AddressDecodeDtoEra
from ..models.address_decode_dto_network import AddressDecodeDtoNetwork
from ..models.address_decode_dto_type import AddressDecodeDtoType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_credential_dto import AddressCredentialDto


T = TypeVar("T", bound="AddressDecodeDto")


@_attrs_define
class AddressDecodeDto:
    """Decoded components of a Cardano address

    Attributes:
        address (None | str | Unset): The address exactly as decoded (whitespace-trimmed) Example:
            addr1qx2fxv2umyhttkxyxp8x0dlpdt3k6cwng5pxj3jhsydzer3n0d3vllmyqwsx5wktcd8cc3sq835lu7drv2xwl2wywfgse35a3x.
        era (AddressDecodeDtoEra | Unset): Address-format era. Every post-Byron format is 'shelley'. Example: shelley.
        network (AddressDecodeDtoNetwork | Unset): Network the address encodes. Absent for Byron addresses: Byron
            carries its network as an optional protocol-magic attribute inside the address's CBOR envelope, and that parsing
            is not performed here, so the network is reported as undetermined rather than guessed. Example: mainnet.
        type_ (AddressDecodeDtoType | Unset): Address type Example: base.
        payment_credential (AddressCredentialDto | None | Unset): Payment (spending) credential. Null for reward and
            Byron addresses.
        stake_credential (AddressCredentialDto | None | Unset): Stake (delegation) credential. Null for enterprise,
            pointer and Byron addresses. For a reward address this holds the address's single credential and
            paymentCredential is null.
    """

    address: None | str | Unset = UNSET
    era: AddressDecodeDtoEra | Unset = UNSET
    network: AddressDecodeDtoNetwork | Unset = UNSET
    type_: AddressDecodeDtoType | Unset = UNSET
    payment_credential: AddressCredentialDto | None | Unset = UNSET
    stake_credential: AddressCredentialDto | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.address_credential_dto import AddressCredentialDto

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        era: str | Unset = UNSET
        if not isinstance(self.era, Unset):
            era = self.era.value

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        payment_credential: dict[str, Any] | None | Unset
        if isinstance(self.payment_credential, Unset):
            payment_credential = UNSET
        elif isinstance(self.payment_credential, AddressCredentialDto):
            payment_credential = self.payment_credential.to_dict()
        else:
            payment_credential = self.payment_credential

        stake_credential: dict[str, Any] | None | Unset
        if isinstance(self.stake_credential, Unset):
            stake_credential = UNSET
        elif isinstance(self.stake_credential, AddressCredentialDto):
            stake_credential = self.stake_credential.to_dict()
        else:
            stake_credential = self.stake_credential

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if era is not UNSET:
            field_dict["era"] = era
        if network is not UNSET:
            field_dict["network"] = network
        if type_ is not UNSET:
            field_dict["type"] = type_
        if payment_credential is not UNSET:
            field_dict["paymentCredential"] = payment_credential
        if stake_credential is not UNSET:
            field_dict["stakeCredential"] = stake_credential

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_credential_dto import AddressCredentialDto

        d = dict(src_dict)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        _era = d.pop("era", UNSET)
        era: AddressDecodeDtoEra | Unset
        if isinstance(_era, Unset):
            era = UNSET
        else:
            era = AddressDecodeDtoEra(_era)

        _network = d.pop("network", UNSET)
        network: AddressDecodeDtoNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = AddressDecodeDtoNetwork(_network)

        _type_ = d.pop("type", UNSET)
        type_: AddressDecodeDtoType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AddressDecodeDtoType(_type_)

        def _parse_payment_credential(data: object) -> AddressCredentialDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_credential_type_0 = AddressCredentialDto.from_dict(data)

                return payment_credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AddressCredentialDto | None | Unset, data)

        payment_credential = _parse_payment_credential(d.pop("paymentCredential", UNSET))

        def _parse_stake_credential(data: object) -> AddressCredentialDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stake_credential_type_0 = AddressCredentialDto.from_dict(data)

                return stake_credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AddressCredentialDto | None | Unset, data)

        stake_credential = _parse_stake_credential(d.pop("stakeCredential", UNSET))

        address_decode_dto = cls(
            address=address,
            era=era,
            network=network,
            type_=type_,
            payment_credential=payment_credential,
            stake_credential=stake_credential,
        )

        address_decode_dto.additional_properties = d
        return address_decode_dto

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
