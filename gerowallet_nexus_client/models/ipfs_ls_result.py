from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ipfs_link import IpfsLink


T = TypeVar("T", bound="IpfsLsResult")


@_attrs_define
class IpfsLsResult:
    """
    Attributes:
        cid (str | Unset):
        links (list[IpfsLink] | Unset):
        truncated (bool | Unset):
    """

    cid: str | Unset = UNSET
    links: list[IpfsLink] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        links: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = []
            for links_item_data in self.links:
                links_item = links_item_data.to_dict()
                links.append(links_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cid is not UNSET:
            field_dict["cid"] = cid
        if links is not UNSET:
            field_dict["links"] = links
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ipfs_link import IpfsLink

        d = dict(src_dict)
        cid = d.pop("cid", UNSET)

        _links = d.pop("links", UNSET)
        links: list[IpfsLink] | Unset = UNSET
        if _links is not UNSET:
            links = []
            for links_item_data in _links:
                links_item = IpfsLink.from_dict(links_item_data)

                links.append(links_item)

        truncated = d.pop("truncated", UNSET)

        ipfs_ls_result = cls(
            cid=cid,
            links=links,
            truncated=truncated,
        )

        ipfs_ls_result.additional_properties = d
        return ipfs_ls_result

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
