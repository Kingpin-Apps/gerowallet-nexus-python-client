from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_data_tax_dex_script import MarketDataTaxDexScript


T = TypeVar("T", bound="MarketDataTaxDexScripts")


@_attrs_define
class MarketDataTaxDexScripts:
    """
    Attributes:
        scripts (list[MarketDataTaxDexScript] | Unset):
        stakeless_order_dexes (list[str] | Unset):
    """

    scripts: list[MarketDataTaxDexScript] | Unset = UNSET
    stakeless_order_dexes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scripts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scripts, Unset):
            scripts = []
            for scripts_item_data in self.scripts:
                scripts_item = scripts_item_data.to_dict()
                scripts.append(scripts_item)

        stakeless_order_dexes: list[str] | Unset = UNSET
        if not isinstance(self.stakeless_order_dexes, Unset):
            stakeless_order_dexes = self.stakeless_order_dexes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scripts is not UNSET:
            field_dict["scripts"] = scripts
        if stakeless_order_dexes is not UNSET:
            field_dict["stakelessOrderDexes"] = stakeless_order_dexes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.market_data_tax_dex_script import MarketDataTaxDexScript

        d = dict(src_dict)
        _scripts = d.pop("scripts", UNSET)
        scripts: list[MarketDataTaxDexScript] | Unset = UNSET
        if _scripts is not UNSET:
            scripts = []
            for scripts_item_data in _scripts:
                scripts_item = MarketDataTaxDexScript.from_dict(scripts_item_data)

                scripts.append(scripts_item)

        stakeless_order_dexes = cast(list[str], d.pop("stakelessOrderDexes", UNSET))

        market_data_tax_dex_scripts = cls(
            scripts=scripts,
            stakeless_order_dexes=stakeless_order_dexes,
        )

        market_data_tax_dex_scripts.additional_properties = d
        return market_data_tax_dex_scripts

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
