from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.d_rep_vote_dto import DRepVoteDto


T = TypeVar("T", bound="DRepVotesPageDto")


@_attrs_define
class DRepVotesPageDto:
    """
    Attributes:
        items (list[DRepVoteDto] | None | Unset):
        page (int | None | Unset):
        page_size (int | None | Unset):
        total (int | None | Unset):
        yes_count (int | None | Unset):
        no_count (int | None | Unset):
        abstain_count (int | None | Unset):
    """

    items: list[DRepVoteDto] | None | Unset = UNSET
    page: int | None | Unset = UNSET
    page_size: int | None | Unset = UNSET
    total: int | None | Unset = UNSET
    yes_count: int | None | Unset = UNSET
    no_count: int | None | Unset = UNSET
    abstain_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        page: int | None | Unset
        if isinstance(self.page, Unset):
            page = UNSET
        else:
            page = self.page

        page_size: int | None | Unset
        if isinstance(self.page_size, Unset):
            page_size = UNSET
        else:
            page_size = self.page_size

        total: int | None | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        yes_count: int | None | Unset
        if isinstance(self.yes_count, Unset):
            yes_count = UNSET
        else:
            yes_count = self.yes_count

        no_count: int | None | Unset
        if isinstance(self.no_count, Unset):
            no_count = UNSET
        else:
            no_count = self.no_count

        abstain_count: int | None | Unset
        if isinstance(self.abstain_count, Unset):
            abstain_count = UNSET
        else:
            abstain_count = self.abstain_count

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
        if yes_count is not UNSET:
            field_dict["yesCount"] = yes_count
        if no_count is not UNSET:
            field_dict["noCount"] = no_count
        if abstain_count is not UNSET:
            field_dict["abstainCount"] = abstain_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.d_rep_vote_dto import DRepVoteDto

        d = dict(src_dict)

        def _parse_items(data: object) -> list[DRepVoteDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = DRepVoteDto.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DRepVoteDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        def _parse_page(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page = _parse_page(d.pop("page", UNSET))

        def _parse_page_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page_size = _parse_page_size(d.pop("pageSize", UNSET))

        def _parse_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        def _parse_yes_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        yes_count = _parse_yes_count(d.pop("yesCount", UNSET))

        def _parse_no_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        no_count = _parse_no_count(d.pop("noCount", UNSET))

        def _parse_abstain_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        abstain_count = _parse_abstain_count(d.pop("abstainCount", UNSET))

        d_rep_votes_page_dto = cls(
            items=items,
            page=page,
            page_size=page_size,
            total=total,
            yes_count=yes_count,
            no_count=no_count,
            abstain_count=abstain_count,
        )

        d_rep_votes_page_dto.additional_properties = d
        return d_rep_votes_page_dto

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
