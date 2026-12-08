from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.solana_asset_transfer_dto_kind import SolanaAssetTransferDtoKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SolanaAssetTransferDto")


@_attrs_define
class SolanaAssetTransferDto:
    """Transfer inputs for a compressed NFT or a Metaplex Core asset

    Attributes:
        id (str | Unset):
        kind (SolanaAssetTransferDtoKind | Unset):
        owner (str | Unset):
        delegate (str | Unset): Compressed: the leaf delegate, the owner when there is none
        frozen (bool | Unset):
        collection (None | str | Unset): Core: the collection the asset's update authority names, which its transfer
            must pass
        tree (str | Unset): Compressed: the Merkle tree
        tree_version (int | Unset): Compressed: the tree's Bubblegum version (1 or 2); only version 1 trees take the V1
            transfer
        root (str | Unset):
        data_hash (str | Unset):
        creator_hash (str | Unset):
        nonce (int | Unset):
        index (int | Unset):
        proof (list[str] | Unset): Compressed: the proof nodes to pass, the canopy's already left off
    """

    id: str | Unset = UNSET
    kind: SolanaAssetTransferDtoKind | Unset = UNSET
    owner: str | Unset = UNSET
    delegate: str | Unset = UNSET
    frozen: bool | Unset = UNSET
    collection: None | str | Unset = UNSET
    tree: str | Unset = UNSET
    tree_version: int | Unset = UNSET
    root: str | Unset = UNSET
    data_hash: str | Unset = UNSET
    creator_hash: str | Unset = UNSET
    nonce: int | Unset = UNSET
    index: int | Unset = UNSET
    proof: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        owner = self.owner

        delegate = self.delegate

        frozen = self.frozen

        collection: None | str | Unset
        if isinstance(self.collection, Unset):
            collection = UNSET
        else:
            collection = self.collection

        tree = self.tree

        tree_version = self.tree_version

        root = self.root

        data_hash = self.data_hash

        creator_hash = self.creator_hash

        nonce = self.nonce

        index = self.index

        proof: list[str] | Unset = UNSET
        if not isinstance(self.proof, Unset):
            proof = self.proof

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if owner is not UNSET:
            field_dict["owner"] = owner
        if delegate is not UNSET:
            field_dict["delegate"] = delegate
        if frozen is not UNSET:
            field_dict["frozen"] = frozen
        if collection is not UNSET:
            field_dict["collection"] = collection
        if tree is not UNSET:
            field_dict["tree"] = tree
        if tree_version is not UNSET:
            field_dict["treeVersion"] = tree_version
        if root is not UNSET:
            field_dict["root"] = root
        if data_hash is not UNSET:
            field_dict["dataHash"] = data_hash
        if creator_hash is not UNSET:
            field_dict["creatorHash"] = creator_hash
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if index is not UNSET:
            field_dict["index"] = index
        if proof is not UNSET:
            field_dict["proof"] = proof

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: SolanaAssetTransferDtoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = SolanaAssetTransferDtoKind(_kind)

        owner = d.pop("owner", UNSET)

        delegate = d.pop("delegate", UNSET)

        frozen = d.pop("frozen", UNSET)

        def _parse_collection(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        collection = _parse_collection(d.pop("collection", UNSET))

        tree = d.pop("tree", UNSET)

        tree_version = d.pop("treeVersion", UNSET)

        root = d.pop("root", UNSET)

        data_hash = d.pop("dataHash", UNSET)

        creator_hash = d.pop("creatorHash", UNSET)

        nonce = d.pop("nonce", UNSET)

        index = d.pop("index", UNSET)

        proof = cast(list[str], d.pop("proof", UNSET))

        solana_asset_transfer_dto = cls(
            id=id,
            kind=kind,
            owner=owner,
            delegate=delegate,
            frozen=frozen,
            collection=collection,
            tree=tree,
            tree_version=tree_version,
            root=root,
            data_hash=data_hash,
            creator_hash=creator_hash,
            nonce=nonce,
            index=index,
            proof=proof,
        )

        solana_asset_transfer_dto.additional_properties = d
        return solana_asset_transfer_dto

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
