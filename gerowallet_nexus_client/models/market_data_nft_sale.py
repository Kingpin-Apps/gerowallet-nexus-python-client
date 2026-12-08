from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataNftSale")


@_attrs_define
class MarketDataNftSale:
    """
    Attributes:
        id (int | Unset):
        policy_id (str | Unset):
        asset_name (str | Unset):
        price_lovelace (int | Unset):
        seller_address (str | Unset):
        buyer_address (str | Unset):
        marketplace (str | Unset):
        tx_hash (str | Unset):
        output_index (int | Unset):
        slot (int | Unset):
        block_time (int | Unset):
        nft_name (str | Unset):
        thumbnail_url (str | Unset):
    """

    id: int | Unset = UNSET
    policy_id: str | Unset = UNSET
    asset_name: str | Unset = UNSET
    price_lovelace: int | Unset = UNSET
    seller_address: str | Unset = UNSET
    buyer_address: str | Unset = UNSET
    marketplace: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    slot: int | Unset = UNSET
    block_time: int | Unset = UNSET
    nft_name: str | Unset = UNSET
    thumbnail_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        policy_id = self.policy_id

        asset_name = self.asset_name

        price_lovelace = self.price_lovelace

        seller_address = self.seller_address

        buyer_address = self.buyer_address

        marketplace = self.marketplace

        tx_hash = self.tx_hash

        output_index = self.output_index

        slot = self.slot

        block_time = self.block_time

        nft_name = self.nft_name

        thumbnail_url = self.thumbnail_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if asset_name is not UNSET:
            field_dict["assetName"] = asset_name
        if price_lovelace is not UNSET:
            field_dict["priceLovelace"] = price_lovelace
        if seller_address is not UNSET:
            field_dict["sellerAddress"] = seller_address
        if buyer_address is not UNSET:
            field_dict["buyerAddress"] = buyer_address
        if marketplace is not UNSET:
            field_dict["marketplace"] = marketplace
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if output_index is not UNSET:
            field_dict["outputIndex"] = output_index
        if slot is not UNSET:
            field_dict["slot"] = slot
        if block_time is not UNSET:
            field_dict["blockTime"] = block_time
        if nft_name is not UNSET:
            field_dict["nftName"] = nft_name
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        policy_id = d.pop("policyId", UNSET)

        asset_name = d.pop("assetName", UNSET)

        price_lovelace = d.pop("priceLovelace", UNSET)

        seller_address = d.pop("sellerAddress", UNSET)

        buyer_address = d.pop("buyerAddress", UNSET)

        marketplace = d.pop("marketplace", UNSET)

        tx_hash = d.pop("txHash", UNSET)

        output_index = d.pop("outputIndex", UNSET)

        slot = d.pop("slot", UNSET)

        block_time = d.pop("blockTime", UNSET)

        nft_name = d.pop("nftName", UNSET)

        thumbnail_url = d.pop("thumbnailUrl", UNSET)

        market_data_nft_sale = cls(
            id=id,
            policy_id=policy_id,
            asset_name=asset_name,
            price_lovelace=price_lovelace,
            seller_address=seller_address,
            buyer_address=buyer_address,
            marketplace=marketplace,
            tx_hash=tx_hash,
            output_index=output_index,
            slot=slot,
            block_time=block_time,
            nft_name=nft_name,
            thumbnail_url=thumbnail_url,
        )

        market_data_nft_sale.additional_properties = d
        return market_data_nft_sale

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
