from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attribute import Attribute
    from ..models.collection import Collection


T = TypeVar("T", bound="SolanaNftDto")


@_attrs_define
class SolanaNftDto:
    """A Solana NFT's metadata

    Attributes:
        mint (str | Unset): The mint address Example: 7Xf4....
        nft (bool | Unset): True when the mint is an NFT: 0 decimals and a supply of 1. Every other field is omitted
            when false.
        standard (None | str | Unset): Token standard: nonFungible, programmableNonFungible, nonFungibleEdition,
            programmableNonFungibleEdition, or null when the metadata does not say
        token_program (str | Unset): Mint program: the SPL Token or Token-2022 program address
        name (str | Unset):
        symbol (str | Unset):
        uri (str | Unset): The off-chain JSON's URL, as the metadata names it
        image (None | str | Unset): Image URL from the off-chain JSON (https, http, ipfs or ar)
        animation_url (None | str | Unset): Animation or video URL from the off-chain JSON
        description (str | Unset):
        external_url (str | Unset):
        collection (Collection | Unset):
        rule_set (None | str | Unset): A programmable NFT's authorization rule set (the account its transfers are
            checked against)
        seller_fee_basis_points (int | Unset):
        is_mutable (bool | Unset):
        attributes (list[Attribute] | Unset): Up to 32 attributes from the off-chain JSON
        off_chain (bool | Unset): True when the off-chain JSON was read
    """

    mint: str | Unset = UNSET
    nft: bool | Unset = UNSET
    standard: None | str | Unset = UNSET
    token_program: str | Unset = UNSET
    name: str | Unset = UNSET
    symbol: str | Unset = UNSET
    uri: str | Unset = UNSET
    image: None | str | Unset = UNSET
    animation_url: None | str | Unset = UNSET
    description: str | Unset = UNSET
    external_url: str | Unset = UNSET
    collection: Collection | Unset = UNSET
    rule_set: None | str | Unset = UNSET
    seller_fee_basis_points: int | Unset = UNSET
    is_mutable: bool | Unset = UNSET
    attributes: list[Attribute] | Unset = UNSET
    off_chain: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mint = self.mint

        nft = self.nft

        standard: None | str | Unset
        if isinstance(self.standard, Unset):
            standard = UNSET
        else:
            standard = self.standard

        token_program = self.token_program

        name = self.name

        symbol = self.symbol

        uri = self.uri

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

        description = self.description

        external_url = self.external_url

        collection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.collection, Unset):
            collection = self.collection.to_dict()

        rule_set: None | str | Unset
        if isinstance(self.rule_set, Unset):
            rule_set = UNSET
        else:
            rule_set = self.rule_set

        seller_fee_basis_points = self.seller_fee_basis_points

        is_mutable = self.is_mutable

        attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = []
            for attributes_item_data in self.attributes:
                attributes_item = attributes_item_data.to_dict()
                attributes.append(attributes_item)

        off_chain = self.off_chain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mint is not UNSET:
            field_dict["mint"] = mint
        if nft is not UNSET:
            field_dict["nft"] = nft
        if standard is not UNSET:
            field_dict["standard"] = standard
        if token_program is not UNSET:
            field_dict["tokenProgram"] = token_program
        if name is not UNSET:
            field_dict["name"] = name
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if uri is not UNSET:
            field_dict["uri"] = uri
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
        if rule_set is not UNSET:
            field_dict["ruleSet"] = rule_set
        if seller_fee_basis_points is not UNSET:
            field_dict["sellerFeeBasisPoints"] = seller_fee_basis_points
        if is_mutable is not UNSET:
            field_dict["isMutable"] = is_mutable
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if off_chain is not UNSET:
            field_dict["offChain"] = off_chain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attribute import Attribute
        from ..models.collection import Collection

        d = dict(src_dict)
        mint = d.pop("mint", UNSET)

        nft = d.pop("nft", UNSET)

        def _parse_standard(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        standard = _parse_standard(d.pop("standard", UNSET))

        token_program = d.pop("tokenProgram", UNSET)

        name = d.pop("name", UNSET)

        symbol = d.pop("symbol", UNSET)

        uri = d.pop("uri", UNSET)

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

        description = d.pop("description", UNSET)

        external_url = d.pop("externalUrl", UNSET)

        _collection = d.pop("collection", UNSET)
        collection: Collection | Unset
        if isinstance(_collection, Unset):
            collection = UNSET
        else:
            collection = Collection.from_dict(_collection)

        def _parse_rule_set(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rule_set = _parse_rule_set(d.pop("ruleSet", UNSET))

        seller_fee_basis_points = d.pop("sellerFeeBasisPoints", UNSET)

        is_mutable = d.pop("isMutable", UNSET)

        _attributes = d.pop("attributes", UNSET)
        attributes: list[Attribute] | Unset = UNSET
        if _attributes is not UNSET:
            attributes = []
            for attributes_item_data in _attributes:
                attributes_item = Attribute.from_dict(attributes_item_data)

                attributes.append(attributes_item)

        off_chain = d.pop("offChain", UNSET)

        solana_nft_dto = cls(
            mint=mint,
            nft=nft,
            standard=standard,
            token_program=token_program,
            name=name,
            symbol=symbol,
            uri=uri,
            image=image,
            animation_url=animation_url,
            description=description,
            external_url=external_url,
            collection=collection,
            rule_set=rule_set,
            seller_fee_basis_points=seller_fee_basis_points,
            is_mutable=is_mutable,
            attributes=attributes,
            off_chain=off_chain,
        )

        solana_nft_dto.additional_properties = d
        return solana_nft_dto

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
