from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.solana_validator_dto import SolanaValidatorDto


T = TypeVar("T", bound="SolanaValidatorsDto")


@_attrs_define
class SolanaValidatorsDto:
    """
    Attributes:
        epoch (int | Unset): The epoch the list was read in
        validators (list[SolanaValidatorDto] | Unset): Voting validators and delinquent ones with stake, most stake
            first
    """

    epoch: int | Unset = UNSET
    validators: list[SolanaValidatorDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        validators: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.validators, Unset):
            validators = []
            for validators_item_data in self.validators:
                validators_item = validators_item_data.to_dict()
                validators.append(validators_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if validators is not UNSET:
            field_dict["validators"] = validators

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.solana_validator_dto import SolanaValidatorDto

        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        _validators = d.pop("validators", UNSET)
        validators: list[SolanaValidatorDto] | Unset = UNSET
        if _validators is not UNSET:
            validators = []
            for validators_item_data in _validators:
                validators_item = SolanaValidatorDto.from_dict(validators_item_data)

                validators.append(validators_item)

        solana_validators_dto = cls(
            epoch=epoch,
            validators=validators,
        )

        solana_validators_dto.additional_properties = d
        return solana_validators_dto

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
