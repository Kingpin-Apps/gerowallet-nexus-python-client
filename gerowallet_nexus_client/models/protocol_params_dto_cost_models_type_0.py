from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.protocol_params_dto_cost_models_type_0_additional_property import (
        ProtocolParamsDtoCostModelsType0AdditionalProperty,
    )


T = TypeVar("T", bound="ProtocolParamsDtoCostModelsType0")


@_attrs_define
class ProtocolParamsDtoCostModelsType0:
    """Plutus cost models per language, keyed by position ("0", "1", ...) in ledger order. Prefer costModelsRaw, which
    carries the same values as ordered arrays and cannot be misread by a client that sorts the keys as text.

    """

    additional_properties: dict[str, ProtocolParamsDtoCostModelsType0AdditionalProperty] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.protocol_params_dto_cost_models_type_0_additional_property import (
            ProtocolParamsDtoCostModelsType0AdditionalProperty,
        )

        d = dict(src_dict)
        protocol_params_dto_cost_models_type_0 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ProtocolParamsDtoCostModelsType0AdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        protocol_params_dto_cost_models_type_0.additional_properties = additional_properties
        return protocol_params_dto_cost_models_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ProtocolParamsDtoCostModelsType0AdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ProtocolParamsDtoCostModelsType0AdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
