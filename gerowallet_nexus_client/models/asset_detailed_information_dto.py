from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
        asset (None | str | Unset):
        policy_id (None | str | Unset):
        asset_name (None | str | Unset):
        asset_name_ascii (None | str | Unset):
        fingerprint (None | str | Unset):
        quantity (None | str | Unset):
        initial_mint_tx_hash (None | str | Unset):
        mint_cnt (int | None | Unset):
        burn_cnt (int | None | Unset):
        mint_or_burn_count (int | None | Unset):
        creation_time (int | None | Unset):
        onchain_metadata (None | str | Unset): JSON text (a serialised object), not an object: the asset's minting-
            transaction metadata as the answering provider returns it, e.g. {"721": {...}}. Filled from Koios when the first
            provider (yaci-store) has no metadata, on a best-effort basis; can remain null when metadata is absent, Koios is
            unavailable, or the fill fails. Decoded per-asset form: POST /api/assets/metadata.
        cip_68_metadata (None | str | Unset): JSON text, not CBOR: {"<CIP-67 label>": <PlutusData in the detailed JSON
            schema>} of the CIP-68 reference datum, as Koios returns it. Filled from Koios when the first provider (yaci-
            store) has no metadata, on a best-effort basis; can remain null when metadata is absent, Koios is unavailable,
            or the fill fails. Decoded form: POST /api/assets/metadata.
        metadata (AssetMetadataDto | None | Unset):
        latest_mint_tx_hash (None | str | Unset):
        latest_mint_time (int | None | Unset):
        holders_by_address (int | None | Unset):
        holders_by_account (int | None | Unset):
    """

    asset: None | str | Unset = UNSET
    policy_id: None | str | Unset = UNSET
    asset_name: None | str | Unset = UNSET
    asset_name_ascii: None | str | Unset = UNSET
    fingerprint: None | str | Unset = UNSET
    quantity: None | str | Unset = UNSET
    initial_mint_tx_hash: None | str | Unset = UNSET
    mint_cnt: int | None | Unset = UNSET
    burn_cnt: int | None | Unset = UNSET
    mint_or_burn_count: int | None | Unset = UNSET
    creation_time: int | None | Unset = UNSET
    onchain_metadata: None | str | Unset = UNSET
    cip_68_metadata: None | str | Unset = UNSET
    metadata: AssetMetadataDto | None | Unset = UNSET
    latest_mint_tx_hash: None | str | Unset = UNSET
    latest_mint_time: int | None | Unset = UNSET
    holders_by_address: int | None | Unset = UNSET
    holders_by_account: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.asset_metadata_dto import AssetMetadataDto

        asset: None | str | Unset
        if isinstance(self.asset, Unset):
            asset = UNSET
        else:
            asset = self.asset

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

        asset_name_ascii: None | str | Unset
        if isinstance(self.asset_name_ascii, Unset):
            asset_name_ascii = UNSET
        else:
            asset_name_ascii = self.asset_name_ascii

        fingerprint: None | str | Unset
        if isinstance(self.fingerprint, Unset):
            fingerprint = UNSET
        else:
            fingerprint = self.fingerprint

        quantity: None | str | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        initial_mint_tx_hash: None | str | Unset
        if isinstance(self.initial_mint_tx_hash, Unset):
            initial_mint_tx_hash = UNSET
        else:
            initial_mint_tx_hash = self.initial_mint_tx_hash

        mint_cnt: int | None | Unset
        if isinstance(self.mint_cnt, Unset):
            mint_cnt = UNSET
        else:
            mint_cnt = self.mint_cnt

        burn_cnt: int | None | Unset
        if isinstance(self.burn_cnt, Unset):
            burn_cnt = UNSET
        else:
            burn_cnt = self.burn_cnt

        mint_or_burn_count: int | None | Unset
        if isinstance(self.mint_or_burn_count, Unset):
            mint_or_burn_count = UNSET
        else:
            mint_or_burn_count = self.mint_or_burn_count

        creation_time: int | None | Unset
        if isinstance(self.creation_time, Unset):
            creation_time = UNSET
        else:
            creation_time = self.creation_time

        onchain_metadata: None | str | Unset
        if isinstance(self.onchain_metadata, Unset):
            onchain_metadata = UNSET
        else:
            onchain_metadata = self.onchain_metadata

        cip_68_metadata: None | str | Unset
        if isinstance(self.cip_68_metadata, Unset):
            cip_68_metadata = UNSET
        else:
            cip_68_metadata = self.cip_68_metadata

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, AssetMetadataDto):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        latest_mint_tx_hash: None | str | Unset
        if isinstance(self.latest_mint_tx_hash, Unset):
            latest_mint_tx_hash = UNSET
        else:
            latest_mint_tx_hash = self.latest_mint_tx_hash

        latest_mint_time: int | None | Unset
        if isinstance(self.latest_mint_time, Unset):
            latest_mint_time = UNSET
        else:
            latest_mint_time = self.latest_mint_time

        holders_by_address: int | None | Unset
        if isinstance(self.holders_by_address, Unset):
            holders_by_address = UNSET
        else:
            holders_by_address = self.holders_by_address

        holders_by_account: int | None | Unset
        if isinstance(self.holders_by_account, Unset):
            holders_by_account = UNSET
        else:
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

        def _parse_asset(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset = _parse_asset(d.pop("asset", UNSET))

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

        def _parse_asset_name_ascii(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_name_ascii = _parse_asset_name_ascii(d.pop("assetNameAscii", UNSET))

        def _parse_fingerprint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fingerprint = _parse_fingerprint(d.pop("fingerprint", UNSET))

        def _parse_quantity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))

        def _parse_initial_mint_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        initial_mint_tx_hash = _parse_initial_mint_tx_hash(d.pop("initialMintTxHash", UNSET))

        def _parse_mint_cnt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mint_cnt = _parse_mint_cnt(d.pop("mintCnt", UNSET))

        def _parse_burn_cnt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        burn_cnt = _parse_burn_cnt(d.pop("burnCnt", UNSET))

        def _parse_mint_or_burn_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mint_or_burn_count = _parse_mint_or_burn_count(d.pop("mintOrBurnCount", UNSET))

        def _parse_creation_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        creation_time = _parse_creation_time(d.pop("creationTime", UNSET))

        def _parse_onchain_metadata(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        onchain_metadata = _parse_onchain_metadata(d.pop("onchainMetadata", UNSET))

        def _parse_cip_68_metadata(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cip_68_metadata = _parse_cip_68_metadata(d.pop("cip68Metadata", UNSET))

        def _parse_metadata(data: object) -> AssetMetadataDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = AssetMetadataDto.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetMetadataDto | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_latest_mint_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latest_mint_tx_hash = _parse_latest_mint_tx_hash(d.pop("latestMintTxHash", UNSET))

        def _parse_latest_mint_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latest_mint_time = _parse_latest_mint_time(d.pop("latestMintTime", UNSET))

        def _parse_holders_by_address(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        holders_by_address = _parse_holders_by_address(d.pop("holdersByAddress", UNSET))

        def _parse_holders_by_account(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        holders_by_account = _parse_holders_by_account(d.pop("holdersByAccount", UNSET))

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
