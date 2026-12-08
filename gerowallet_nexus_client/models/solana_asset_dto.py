from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        id (None | str | Unset): The asset id (base58)
        kind (SolanaAssetDtoKind | Unset): compressed (Bubblegum) or core (Metaplex Core)
        name (None | str | Unset):
        symbol (None | str | Unset):
        image (None | str | Unset):
        animation_url (None | str | Unset):
        description (None | str | Unset):
        external_url (None | str | Unset):
        collection (Collection | None | Unset): The collection the asset belongs to. DAS lists only verified
            collections.
        attributes (list[Attribute] | None | Unset): Up to 32 attributes
        frozen (bool | None | Unset):
        mutable (bool | None | Unset):
    """

    id: None | str | Unset = UNSET
    kind: SolanaAssetDtoKind | Unset = UNSET
    name: None | str | Unset = UNSET
    symbol: None | str | Unset = UNSET
    image: None | str | Unset = UNSET
    animation_url: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    external_url: None | str | Unset = UNSET
    collection: Collection | None | Unset = UNSET
    attributes: list[Attribute] | None | Unset = UNSET
    frozen: bool | None | Unset = UNSET
    mutable: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.collection import Collection

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        image: None | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        animation_url: None | str | Unset
        if isinstance(self.animation_url, Unset):
            animation_url = UNSET
        else:
            animation_url = self.animation_url

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        external_url: None | str | Unset
        if isinstance(self.external_url, Unset):
            external_url = UNSET
        else:
            external_url = self.external_url

        collection: dict[str, Any] | None | Unset
        if isinstance(self.collection, Unset):
            collection = UNSET
        elif isinstance(self.collection, Collection):
            collection = self.collection.to_dict()
        else:
            collection = self.collection

        attributes: list[dict[str, Any]] | None | Unset
        if isinstance(self.attributes, Unset):
            attributes = UNSET
        elif isinstance(self.attributes, list):
            attributes = []
            for attributes_type_0_item_data in self.attributes:
                attributes_type_0_item = attributes_type_0_item_data.to_dict()
                attributes.append(attributes_type_0_item)

        else:
            attributes = self.attributes

        frozen: bool | None | Unset
        if isinstance(self.frozen, Unset):
            frozen = UNSET
        else:
            frozen = self.frozen

        mutable: bool | None | Unset
        if isinstance(self.mutable, Unset):
            mutable = UNSET
        else:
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

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _kind = d.pop("kind", UNSET)
        kind: SolanaAssetDtoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = SolanaAssetDtoKind(_kind)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))

        def _parse_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image = _parse_image(d.pop("image", UNSET))

        def _parse_animation_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        animation_url = _parse_animation_url(d.pop("animationUrl", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_external_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_url = _parse_external_url(d.pop("externalUrl", UNSET))

        def _parse_collection(data: object) -> Collection | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                collection_type_0 = Collection.from_dict(data)

                return collection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Collection | None | Unset, data)

        collection = _parse_collection(d.pop("collection", UNSET))

        def _parse_attributes(data: object) -> list[Attribute] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attributes_type_0 = []
                _attributes_type_0 = data
                for attributes_type_0_item_data in _attributes_type_0:
                    attributes_type_0_item = Attribute.from_dict(attributes_type_0_item_data)

                    attributes_type_0.append(attributes_type_0_item)

                return attributes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Attribute] | None | Unset, data)

        attributes = _parse_attributes(d.pop("attributes", UNSET))

        def _parse_frozen(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        frozen = _parse_frozen(d.pop("frozen", UNSET))

        def _parse_mutable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mutable = _parse_mutable(d.pop("mutable", UNSET))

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
