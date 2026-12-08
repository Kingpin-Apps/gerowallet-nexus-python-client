from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketDataNftSale")


@_attrs_define
class MarketDataNftSale:
    """
    Attributes:
        id (int | None | Unset):
        policy_id (None | str | Unset):
        asset_name (None | str | Unset):
        price_lovelace (int | None | Unset):
        seller_address (None | str | Unset):
        buyer_address (None | str | Unset):
        marketplace (None | str | Unset):
        tx_hash (None | str | Unset):
        output_index (int | None | Unset):
        slot (int | None | Unset):
        block_time (int | None | Unset):
        nft_name (None | str | Unset):
        thumbnail_url (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    policy_id: None | str | Unset = UNSET
    asset_name: None | str | Unset = UNSET
    price_lovelace: int | None | Unset = UNSET
    seller_address: None | str | Unset = UNSET
    buyer_address: None | str | Unset = UNSET
    marketplace: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    output_index: int | None | Unset = UNSET
    slot: int | None | Unset = UNSET
    block_time: int | None | Unset = UNSET
    nft_name: None | str | Unset = UNSET
    thumbnail_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        policy_id: None | str | Unset
        if isinstance(self.policy_id, Unset):
            policy_id = UNSET
        else:
            policy_id = self.policy_id

        asset_name: None | str | Unset
        if isinstance(self.asset_name, Unset):
            asset_name = UNSET
        else:
            asset_name = self.asset_name

        price_lovelace: int | None | Unset
        if isinstance(self.price_lovelace, Unset):
            price_lovelace = UNSET
        else:
            price_lovelace = self.price_lovelace

        seller_address: None | str | Unset
        if isinstance(self.seller_address, Unset):
            seller_address = UNSET
        else:
            seller_address = self.seller_address

        buyer_address: None | str | Unset
        if isinstance(self.buyer_address, Unset):
            buyer_address = UNSET
        else:
            buyer_address = self.buyer_address

        marketplace: None | str | Unset
        if isinstance(self.marketplace, Unset):
            marketplace = UNSET
        else:
            marketplace = self.marketplace

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        output_index: int | None | Unset
        if isinstance(self.output_index, Unset):
            output_index = UNSET
        else:
            output_index = self.output_index

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        block_time: int | None | Unset
        if isinstance(self.block_time, Unset):
            block_time = UNSET
        else:
            block_time = self.block_time

        nft_name: None | str | Unset
        if isinstance(self.nft_name, Unset):
            nft_name = UNSET
        else:
            nft_name = self.nft_name

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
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

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        policy_id = _parse_policy_id(d.pop("policyId", UNSET))

        def _parse_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_name = _parse_asset_name(d.pop("assetName", UNSET))

        def _parse_price_lovelace(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_lovelace = _parse_price_lovelace(d.pop("priceLovelace", UNSET))

        def _parse_seller_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller_address = _parse_seller_address(d.pop("sellerAddress", UNSET))

        def _parse_buyer_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buyer_address = _parse_buyer_address(d.pop("buyerAddress", UNSET))

        def _parse_marketplace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        marketplace = _parse_marketplace(d.pop("marketplace", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_output_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_index = _parse_output_index(d.pop("outputIndex", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_block_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        block_time = _parse_block_time(d.pop("blockTime", UNSET))

        def _parse_nft_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nft_name = _parse_nft_name(d.pop("nftName", UNSET))

        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))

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
