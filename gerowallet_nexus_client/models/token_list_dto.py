from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.token_dto import TokenDto


T = TypeVar("T", bound="TokenListDto")


@_attrs_define
class TokenListDto:
    """
    Attributes:
        network (str | Unset):
        as_of_block (int | Unset):
        total (int | Unset):
        tokens (list[TokenDto] | Unset):
    """

    network: str | Unset = UNSET
    as_of_block: int | Unset = UNSET
    total: int | Unset = UNSET
    tokens: list[TokenDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network = self.network

        as_of_block = self.as_of_block

        total = self.total

        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network is not UNSET:
            field_dict["network"] = network
        if as_of_block is not UNSET:
            field_dict["asOfBlock"] = as_of_block
        if total is not UNSET:
            field_dict["total"] = total
        if tokens is not UNSET:
            field_dict["tokens"] = tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_dto import TokenDto

        d = dict(src_dict)
        network = d.pop("network", UNSET)

        as_of_block = d.pop("asOfBlock", UNSET)

        total = d.pop("total", UNSET)

        _tokens = d.pop("tokens", UNSET)
        tokens: list[TokenDto] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = TokenDto.from_dict(tokens_item_data)

                tokens.append(tokens_item)

        token_list_dto = cls(
            network=network,
            as_of_block=as_of_block,
            total=total,
            tokens=tokens,
        )

        token_list_dto.additional_properties = d
        return token_list_dto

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
