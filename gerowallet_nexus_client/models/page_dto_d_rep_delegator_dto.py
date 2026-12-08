from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.d_rep_delegator_dto import DRepDelegatorDto


T = TypeVar("T", bound="PageDtoDRepDelegatorDto")


@_attrs_define
class PageDtoDRepDelegatorDto:
    """
    Attributes:
        items (list[DRepDelegatorDto] | Unset):
        page (int | Unset):
        page_size (int | Unset):
        total (int | Unset):
    """

    items: list[DRepDelegatorDto] | Unset = UNSET
    page: int | Unset = UNSET
    page_size: int | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        page = self.page

        page_size = self.page_size

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.d_rep_delegator_dto import DRepDelegatorDto

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[DRepDelegatorDto] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = DRepDelegatorDto.from_dict(items_item_data)

                items.append(items_item)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total = d.pop("total", UNSET)

        page_dto_d_rep_delegator_dto = cls(
            items=items,
            page=page,
            page_size=page_size,
            total=total,
        )

        page_dto_d_rep_delegator_dto.additional_properties = d
        return page_dto_d_rep_delegator_dto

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
