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
        mint (None | str | Unset): The mint address Example: 7Xf4....
        nft (bool | None | Unset): True when the mint is an NFT: 0 decimals and a supply of 1. Every other field is
            omitted when false.
        standard (None | str | Unset): Token standard: nonFungible, programmableNonFungible, nonFungibleEdition,
            programmableNonFungibleEdition, or null when the metadata does not say
        token_program (None | str | Unset): Mint program: the SPL Token or Token-2022 program address
        name (None | str | Unset):
        symbol (None | str | Unset):
        uri (None | str | Unset): The off-chain JSON's URL, as the metadata names it
        image (None | str | Unset): Image URL from the off-chain JSON (https, http, ipfs or ar)
        animation_url (None | str | Unset): Animation or video URL from the off-chain JSON
        description (None | str | Unset):
        external_url (None | str | Unset):
        collection (Collection | None | Unset): The collection the metadata names, and whether its authority verified it
        rule_set (None | str | Unset): A programmable NFT's authorization rule set (the account its transfers are
            checked against)
        seller_fee_basis_points (int | None | Unset):
        is_mutable (bool | None | Unset):
        attributes (list[Attribute] | None | Unset): Up to 32 attributes from the off-chain JSON
        off_chain (bool | None | Unset): True when the off-chain JSON was read
    """

    mint: None | str | Unset = UNSET
    nft: bool | None | Unset = UNSET
    standard: None | str | Unset = UNSET
    token_program: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    symbol: None | str | Unset = UNSET
    uri: None | str | Unset = UNSET
    image: None | str | Unset = UNSET
    animation_url: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    external_url: None | str | Unset = UNSET
    collection: Collection | None | Unset = UNSET
    rule_set: None | str | Unset = UNSET
    seller_fee_basis_points: int | None | Unset = UNSET
    is_mutable: bool | None | Unset = UNSET
    attributes: list[Attribute] | None | Unset = UNSET
    off_chain: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.collection import Collection

        mint: None | str | Unset
        if isinstance(self.mint, Unset):
            mint = UNSET
        else:
            mint = self.mint

        nft: bool | None | Unset
        if isinstance(self.nft, Unset):
            nft = UNSET
        else:
            nft = self.nft

        standard: None | str | Unset
        if isinstance(self.standard, Unset):
            standard = UNSET
        else:
            standard = self.standard

        token_program: None | str | Unset
        if isinstance(self.token_program, Unset):
            token_program = UNSET
        else:
            token_program = self.token_program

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

        uri: None | str | Unset
        if isinstance(self.uri, Unset):
            uri = UNSET
        else:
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

        rule_set: None | str | Unset
        if isinstance(self.rule_set, Unset):
            rule_set = UNSET
        else:
            rule_set = self.rule_set

        seller_fee_basis_points: int | None | Unset
        if isinstance(self.seller_fee_basis_points, Unset):
            seller_fee_basis_points = UNSET
        else:
            seller_fee_basis_points = self.seller_fee_basis_points

        is_mutable: bool | None | Unset
        if isinstance(self.is_mutable, Unset):
            is_mutable = UNSET
        else:
            is_mutable = self.is_mutable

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

        off_chain: bool | None | Unset
        if isinstance(self.off_chain, Unset):
            off_chain = UNSET
        else:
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

        def _parse_mint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mint = _parse_mint(d.pop("mint", UNSET))

        def _parse_nft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        nft = _parse_nft(d.pop("nft", UNSET))

        def _parse_standard(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        standard = _parse_standard(d.pop("standard", UNSET))

        def _parse_token_program(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_program = _parse_token_program(d.pop("tokenProgram", UNSET))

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

        def _parse_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uri = _parse_uri(d.pop("uri", UNSET))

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

        def _parse_rule_set(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rule_set = _parse_rule_set(d.pop("ruleSet", UNSET))

        def _parse_seller_fee_basis_points(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        seller_fee_basis_points = _parse_seller_fee_basis_points(d.pop("sellerFeeBasisPoints", UNSET))

        def _parse_is_mutable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_mutable = _parse_is_mutable(d.pop("isMutable", UNSET))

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

        def _parse_off_chain(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        off_chain = _parse_off_chain(d.pop("offChain", UNSET))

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
