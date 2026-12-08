from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        epoch (int | None | Unset): The epoch the list was read in
        validators (list[SolanaValidatorDto] | None | Unset): Voting validators and delinquent ones with stake, most
            stake first
    """

    epoch: int | None | Unset = UNSET
    validators: list[SolanaValidatorDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        validators: list[dict[str, Any]] | None | Unset
        if isinstance(self.validators, Unset):
            validators = UNSET
        elif isinstance(self.validators, list):
            validators = []
            for validators_type_0_item_data in self.validators:
                validators_type_0_item = validators_type_0_item_data.to_dict()
                validators.append(validators_type_0_item)

        else:
            validators = self.validators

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

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_validators(data: object) -> list[SolanaValidatorDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                validators_type_0 = []
                _validators_type_0 = data
                for validators_type_0_item_data in _validators_type_0:
                    validators_type_0_item = SolanaValidatorDto.from_dict(validators_type_0_item_data)

                    validators_type_0.append(validators_type_0_item)

                return validators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SolanaValidatorDto] | None | Unset, data)

        validators = _parse_validators(d.pop("validators", UNSET))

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
