from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenDto")


@_attrs_define
class TokenDto:
    """
    Attributes:
        token_type (str | Unset):
        kind (str | Unset):
        symbol (str | Unset):
        name (str | Unset):
        decimals (int | Unset):
        image_url (str | Unset):
        image_sha_256 (str | Unset):
        metadata_source (str | Unset):
        verified (bool | Unset):
        issuer_contract (str | Unset):
        first_seen_block (int | Unset):
        holders (int | Unset):
        supply_observed (str | Unset):
    """

    token_type: str | Unset = UNSET
    kind: str | Unset = UNSET
    symbol: str | Unset = UNSET
    name: str | Unset = UNSET
    decimals: int | Unset = UNSET
    image_url: str | Unset = UNSET
    image_sha_256: str | Unset = UNSET
    metadata_source: str | Unset = UNSET
    verified: bool | Unset = UNSET
    issuer_contract: str | Unset = UNSET
    first_seen_block: int | Unset = UNSET
    holders: int | Unset = UNSET
    supply_observed: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_type = self.token_type

        kind = self.kind

        symbol = self.symbol

        name = self.name

        decimals = self.decimals

        image_url = self.image_url

        image_sha_256 = self.image_sha_256

        metadata_source = self.metadata_source

        verified = self.verified

        issuer_contract = self.issuer_contract

        first_seen_block = self.first_seen_block

        holders = self.holders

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
        token_type = d.pop("tokenType", UNSET)

        kind = d.pop("kind", UNSET)

        symbol = d.pop("symbol", UNSET)

        name = d.pop("name", UNSET)

        decimals = d.pop("decimals", UNSET)

        image_url = d.pop("imageUrl", UNSET)

        image_sha_256 = d.pop("imageSha256", UNSET)

        metadata_source = d.pop("metadataSource", UNSET)

        verified = d.pop("verified", UNSET)

        issuer_contract = d.pop("issuerContract", UNSET)

        first_seen_block = d.pop("firstSeenBlock", UNSET)

        holders = d.pop("holders", UNSET)

        supply_observed = d.pop("supplyObserved", UNSET)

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
