from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenDto")


@_attrs_define
class TokenDto:
    """
    Attributes:
        token_type (None | str | Unset):
        kind (None | str | Unset):
        symbol (None | str | Unset):
        name (None | str | Unset):
        decimals (int | None | Unset):
        image_url (None | str | Unset):
        image_sha_256 (None | str | Unset):
        metadata_source (None | str | Unset):
        verified (bool | None | Unset):
        issuer_contract (None | str | Unset):
        first_seen_block (int | None | Unset):
        holders (int | None | Unset):
        supply_observed (None | str | Unset):
    """

    token_type: None | str | Unset = UNSET
    kind: None | str | Unset = UNSET
    symbol: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    decimals: int | None | Unset = UNSET
    image_url: None | str | Unset = UNSET
    image_sha_256: None | str | Unset = UNSET
    metadata_source: None | str | Unset = UNSET
    verified: bool | None | Unset = UNSET
    issuer_contract: None | str | Unset = UNSET
    first_seen_block: int | None | Unset = UNSET
    holders: int | None | Unset = UNSET
    supply_observed: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_type: None | str | Unset
        if isinstance(self.token_type, Unset):
            token_type = UNSET
        else:
            token_type = self.token_type

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        image_sha_256: None | str | Unset
        if isinstance(self.image_sha_256, Unset):
            image_sha_256 = UNSET
        else:
            image_sha_256 = self.image_sha_256

        metadata_source: None | str | Unset
        if isinstance(self.metadata_source, Unset):
            metadata_source = UNSET
        else:
            metadata_source = self.metadata_source

        verified: bool | None | Unset
        if isinstance(self.verified, Unset):
            verified = UNSET
        else:
            verified = self.verified

        issuer_contract: None | str | Unset
        if isinstance(self.issuer_contract, Unset):
            issuer_contract = UNSET
        else:
            issuer_contract = self.issuer_contract

        first_seen_block: int | None | Unset
        if isinstance(self.first_seen_block, Unset):
            first_seen_block = UNSET
        else:
            first_seen_block = self.first_seen_block

        holders: int | None | Unset
        if isinstance(self.holders, Unset):
            holders = UNSET
        else:
            holders = self.holders

        supply_observed: None | str | Unset
        if isinstance(self.supply_observed, Unset):
            supply_observed = UNSET
        else:
            supply_observed = self.supply_observed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if token_type is not UNSET:
            field_dict["tokenType"] = token_type
        if kind is not UNSET:
            field_dict["kind"] = kind
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if name is not UNSET:
            field_dict["name"] = name
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if image_sha_256 is not UNSET:
            field_dict["imageSha256"] = image_sha_256
        if metadata_source is not UNSET:
            field_dict["metadataSource"] = metadata_source
        if verified is not UNSET:
            field_dict["verified"] = verified
        if issuer_contract is not UNSET:
            field_dict["issuerContract"] = issuer_contract
        if first_seen_block is not UNSET:
            field_dict["firstSeenBlock"] = first_seen_block
        if holders is not UNSET:
            field_dict["holders"] = holders
        if supply_observed is not UNSET:
            field_dict["supplyObserved"] = supply_observed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_token_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_type = _parse_token_type(d.pop("tokenType", UNSET))

        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))

        def _parse_image_sha_256(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_sha_256 = _parse_image_sha_256(d.pop("imageSha256", UNSET))

        def _parse_metadata_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metadata_source = _parse_metadata_source(d.pop("metadataSource", UNSET))

        def _parse_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verified = _parse_verified(d.pop("verified", UNSET))

        def _parse_issuer_contract(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer_contract = _parse_issuer_contract(d.pop("issuerContract", UNSET))

        def _parse_first_seen_block(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        first_seen_block = _parse_first_seen_block(d.pop("firstSeenBlock", UNSET))

        def _parse_holders(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        holders = _parse_holders(d.pop("holders", UNSET))

        def _parse_supply_observed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supply_observed = _parse_supply_observed(d.pop("supplyObserved", UNSET))

        token_dto = cls(
            token_type=token_type,
            kind=kind,
            symbol=symbol,
            name=name,
            decimals=decimals,
            image_url=image_url,
            image_sha_256=image_sha_256,
            metadata_source=metadata_source,
            verified=verified,
            issuer_contract=issuer_contract,
            first_seen_block=first_seen_block,
            holders=holders,
            supply_observed=supply_observed,
        )

        token_dto.additional_properties = d
        return token_dto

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
