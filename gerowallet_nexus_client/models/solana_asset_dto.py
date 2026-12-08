from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.solana_asset_dto_kind import SolanaAssetDtoKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attribute import Attribute
    from ..models.collection import Collection


T = TypeVar("T", bound="SolanaAssetDto")


@_attrs_define
class SolanaAssetDto:
    """A compressed NFT or Metaplex Core asset

    Attributes:
        id (str | Unset): The asset id (base58)
        kind (SolanaAssetDtoKind | Unset): compressed (Bubblegum) or core (Metaplex Core)
        name (str | Unset):
        symbol (str | Unset):
        image (str | Unset):
        animation_url (str | Unset):
        description (str | Unset):
        external_url (str | Unset):
        collection (Collection | Unset):
        attributes (list[Attribute] | Unset): Up to 32 attributes
        frozen (bool | Unset):
        mutable (bool | Unset):
    """

    id: str | Unset = UNSET
    kind: SolanaAssetDtoKind | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    image: str | Unset = UNSET
    animation_url: str | Unset = UNSET
    description: str | Unset = UNSET
    external_url: str | Unset = UNSET
    collection: Collection | Unset = UNSET
    attributes: list[Attribute] | Unset = UNSET
    frozen: bool | Unset = UNSET
    mutable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        symbol = self.symbol

        image = self.image

        animation_url = self.animation_url

        description = self.description

        external_url = self.external_url

        collection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.collection, Unset):
            collection = self.collection.to_dict()

        attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = []
            for attributes_item_data in self.attributes:
                attributes_item = attributes_item_data.to_dict()
                attributes.append(attributes_item)

        frozen = self.frozen

        mutable = self.mutable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if image is not UNSET:
            field_dict["image"] = image
        if animation_url is not UNSET:
            field_dict["animationUrl"] = animation_url
        if description is not UNSET:
            field_dict["description"] = description
        if external_url is not UNSET:
            field_dict["externalUrl"] = external_url
        if collection is not UNSET:
            field_dict["collection"] = collection
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if frozen is not UNSET:
            field_dict["frozen"] = frozen
        if mutable is not UNSET:
            field_dict["mutable"] = mutable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attribute import Attribute
        from ..models.collection import Collection

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: SolanaAssetDtoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = SolanaAssetDtoKind(_kind)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        image = d.pop("image", UNSET)

        animation_url = d.pop("animationUrl", UNSET)

        description = d.pop("description", UNSET)

        external_url = d.pop("externalUrl", UNSET)

        _collection = d.pop("collection", UNSET)
        collection: Collection | Unset
        if isinstance(_collection, Unset):
            collection = UNSET
        else:
            collection = Collection.from_dict(_collection)

        _attributes = d.pop("attributes", UNSET)
        attributes: list[Attribute] | Unset = UNSET
        if _attributes is not UNSET:
            attributes = []
            for attributes_item_data in _attributes:
                attributes_item = Attribute.from_dict(attributes_item_data)

                attributes.append(attributes_item)

        frozen = d.pop("frozen", UNSET)

        mutable = d.pop("mutable", UNSET)

        solana_asset_dto = cls(
            id=id,
            kind=kind,
            name=name,
            symbol=symbol,
            image=image,
            animation_url=animation_url,
            description=description,
            external_url=external_url,
            collection=collection,
            attributes=attributes,
            frozen=frozen,
            mutable=mutable,
        )

        solana_asset_dto.additional_properties = d
        return solana_asset_dto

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
