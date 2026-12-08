from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_metadata_dto import AssetMetadataDto


T = TypeVar("T", bound="AssetDetailedInformationDto")


@_attrs_define
class AssetDetailedInformationDto:
    """
    Attributes:
        asset (str | Unset):
        policy_id (str | Unset):
        asset_name (str | Unset):
        asset_name_ascii (str | Unset):
        fingerprint (str | Unset):
        quantity (str | Unset):
        initial_mint_tx_hash (str | Unset):
        mint_cnt (int | Unset):
        burn_cnt (int | Unset):
        mint_or_burn_count (int | Unset):
        creation_time (int | Unset):
        onchain_metadata (str | Unset): JSON text (a serialised object), not an object: the asset's minting-transaction
            metadata as the answering provider returns it, e.g. {"721": {...}}. Filled from Koios when the first provider
            (yaci-store) has no metadata, on a best-effort basis; can remain null when metadata is absent, Koios is
            unavailable, or the fill fails. Decoded per-asset form: POST /api/assets/metadata.
        cip_68_metadata (str | Unset): JSON text, not CBOR: {"<CIP-67 label>": <PlutusData in the detailed JSON schema>}
            of the CIP-68 reference datum, as Koios returns it. Filled from Koios when the first provider (yaci-store) has
            no metadata, on a best-effort basis; can remain null when metadata is absent, Koios is unavailable, or the fill
            fails. Decoded form: POST /api/assets/metadata.
        metadata (AssetMetadataDto | Unset):
        latest_mint_tx_hash (str | Unset):
        latest_mint_time (int | Unset):
        holders_by_address (int | Unset):
        holders_by_account (int | Unset):
    """

    asset: str | Unset = UNSET
    policy_id: str | Unset = UNSET
    asset_name: str | Unset = UNSET
    asset_name_ascii: str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    quantity: str | Unset = UNSET
    initial_mint_tx_hash: str | Unset = UNSET
    mint_cnt: int | Unset = UNSET
    burn_cnt: int | Unset = UNSET
    mint_or_burn_count: int | Unset = UNSET
    creation_time: int | Unset = UNSET
    onchain_metadata: str | Unset = UNSET
    cip_68_metadata: str | Unset = UNSET
    metadata: AssetMetadataDto | Unset = UNSET
    latest_mint_tx_hash: str | Unset = UNSET
    latest_mint_time: int | Unset = UNSET
    holders_by_address: int | Unset = UNSET
    holders_by_account: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset = self.asset

        policy_id = self.policy_id

        asset_name = self.asset_name

        asset_name_ascii = self.asset_name_ascii

        fingerprint = self.fingerprint

        quantity = self.quantity

        initial_mint_tx_hash = self.initial_mint_tx_hash

        mint_cnt = self.mint_cnt

        burn_cnt = self.burn_cnt

        mint_or_burn_count = self.mint_or_burn_count

        creation_time = self.creation_time

        onchain_metadata = self.onchain_metadata

        cip_68_metadata = self.cip_68_metadata

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        latest_mint_tx_hash = self.latest_mint_tx_hash

        latest_mint_time = self.latest_mint_time

        holders_by_address = self.holders_by_address

        holders_by_account = self.holders_by_account

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset is not UNSET:
            field_dict["asset"] = asset
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if asset_name is not UNSET:
            field_dict["assetName"] = asset_name
        if asset_name_ascii is not UNSET:
            field_dict["assetNameAscii"] = asset_name_ascii
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if initial_mint_tx_hash is not UNSET:
            field_dict["initialMintTxHash"] = initial_mint_tx_hash
        if mint_cnt is not UNSET:
            field_dict["mintCnt"] = mint_cnt
        if burn_cnt is not UNSET:
            field_dict["burnCnt"] = burn_cnt
        if mint_or_burn_count is not UNSET:
            field_dict["mintOrBurnCount"] = mint_or_burn_count
        if creation_time is not UNSET:
            field_dict["creationTime"] = creation_time
        if onchain_metadata is not UNSET:
            field_dict["onchainMetadata"] = onchain_metadata
        if cip_68_metadata is not UNSET:
            field_dict["cip68Metadata"] = cip_68_metadata
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if latest_mint_tx_hash is not UNSET:
            field_dict["latestMintTxHash"] = latest_mint_tx_hash
        if latest_mint_time is not UNSET:
            field_dict["latestMintTime"] = latest_mint_time
        if holders_by_address is not UNSET:
            field_dict["holdersByAddress"] = holders_by_address
        if holders_by_account is not UNSET:
            field_dict["holdersByAccount"] = holders_by_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_metadata_dto import AssetMetadataDto

        d = dict(src_dict)
        asset = d.pop("asset", UNSET)

        policy_id = d.pop("policyId", UNSET)

        asset_name = d.pop("assetName", UNSET)

        asset_name_ascii = d.pop("assetNameAscii", UNSET)

        fingerprint = d.pop("fingerprint", UNSET)

        quantity = d.pop("quantity", UNSET)

        initial_mint_tx_hash = d.pop("initialMintTxHash", UNSET)

        mint_cnt = d.pop("mintCnt", UNSET)

        burn_cnt = d.pop("burnCnt", UNSET)

        mint_or_burn_count = d.pop("mintOrBurnCount", UNSET)

        creation_time = d.pop("creationTime", UNSET)

        onchain_metadata = d.pop("onchainMetadata", UNSET)

        cip_68_metadata = d.pop("cip68Metadata", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: AssetMetadataDto | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = AssetMetadataDto.from_dict(_metadata)

        latest_mint_tx_hash = d.pop("latestMintTxHash", UNSET)

        latest_mint_time = d.pop("latestMintTime", UNSET)

        holders_by_address = d.pop("holdersByAddress", UNSET)

        holders_by_account = d.pop("holdersByAccount", UNSET)

        asset_detailed_information_dto = cls(
            asset=asset,
            policy_id=policy_id,
            asset_name=asset_name,
            asset_name_ascii=asset_name_ascii,
            fingerprint=fingerprint,
            quantity=quantity,
            initial_mint_tx_hash=initial_mint_tx_hash,
            mint_cnt=mint_cnt,
            burn_cnt=burn_cnt,
            mint_or_burn_count=mint_or_burn_count,
            creation_time=creation_time,
            onchain_metadata=onchain_metadata,
            cip_68_metadata=cip_68_metadata,
            metadata=metadata,
            latest_mint_tx_hash=latest_mint_tx_hash,
            latest_mint_time=latest_mint_time,
            holders_by_address=holders_by_address,
            holders_by_account=holders_by_account,
        )

        asset_detailed_information_dto.additional_properties = d
        return asset_detailed_information_dto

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
