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
        id (None | str | Unset):
        kind (SolanaAssetTransferDtoKind | Unset):
        owner (None | str | Unset):
        delegate (None | str | Unset): Compressed: the leaf delegate, the owner when there is none
        frozen (bool | None | Unset):
        collection (None | str | Unset): Core: the collection the asset's update authority names, which its transfer
            must pass
        tree (None | str | Unset): Compressed: the Merkle tree
        tree_version (int | None | Unset): Compressed: the tree's Bubblegum version (1 or 2); only version 1 trees take
            the V1 transfer
        root (None | str | Unset):
        data_hash (None | str | Unset):
        creator_hash (None | str | Unset):
        nonce (int | None | Unset):
        index (int | None | Unset):
        proof (list[str] | None | Unset): Compressed: the proof nodes to pass, the canopy's already left off
    """

    id: None | str | Unset = UNSET
    kind: SolanaAssetTransferDtoKind | Unset = UNSET
    owner: None | str | Unset = UNSET
    delegate: None | str | Unset = UNSET
    frozen: bool | None | Unset = UNSET
    collection: None | str | Unset = UNSET
    tree: None | str | Unset = UNSET
    tree_version: int | None | Unset = UNSET
    root: None | str | Unset = UNSET
    data_hash: None | str | Unset = UNSET
    creator_hash: None | str | Unset = UNSET
    nonce: int | None | Unset = UNSET
    index: int | None | Unset = UNSET
    proof: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        owner: None | str | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        else:
            owner = self.owner

        delegate: None | str | Unset
        if isinstance(self.delegate, Unset):
            delegate = UNSET
        else:
            delegate = self.delegate

        frozen: bool | None | Unset
        if isinstance(self.frozen, Unset):
            frozen = UNSET
        else:
            frozen = self.frozen

        collection: None | str | Unset
        if isinstance(self.collection, Unset):
            collection = UNSET
        else:
            collection = self.collection

        tree: None | str | Unset
        if isinstance(self.tree, Unset):
            tree = UNSET
        else:
            tree = self.tree

        tree_version: int | None | Unset
        if isinstance(self.tree_version, Unset):
            tree_version = UNSET
        else:
            tree_version = self.tree_version

        root: None | str | Unset
        if isinstance(self.root, Unset):
            root = UNSET
        else:
            root = self.root

        data_hash: None | str | Unset
        if isinstance(self.data_hash, Unset):
            data_hash = UNSET
        else:
            data_hash = self.data_hash

        creator_hash: None | str | Unset
        if isinstance(self.creator_hash, Unset):
            creator_hash = UNSET
        else:
            creator_hash = self.creator_hash

        nonce: int | None | Unset
        if isinstance(self.nonce, Unset):
            nonce = UNSET
        else:
            nonce = self.nonce

        index: int | None | Unset
        if isinstance(self.index, Unset):
            index = UNSET
        else:
            index = self.index

        proof: list[str] | None | Unset
        if isinstance(self.proof, Unset):
            proof = UNSET
        elif isinstance(self.proof, list):
            proof = self.proof

        else:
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

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _kind = d.pop("kind", UNSET)
        kind: SolanaAssetTransferDtoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = SolanaAssetTransferDtoKind(_kind)

        def _parse_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        def _parse_delegate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delegate = _parse_delegate(d.pop("delegate", UNSET))

        def _parse_frozen(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        frozen = _parse_frozen(d.pop("frozen", UNSET))

        def _parse_collection(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        collection = _parse_collection(d.pop("collection", UNSET))

        def _parse_tree(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tree = _parse_tree(d.pop("tree", UNSET))

        def _parse_tree_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tree_version = _parse_tree_version(d.pop("treeVersion", UNSET))

        def _parse_root(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        root = _parse_root(d.pop("root", UNSET))

        def _parse_data_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_hash = _parse_data_hash(d.pop("dataHash", UNSET))

        def _parse_creator_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        creator_hash = _parse_creator_hash(d.pop("creatorHash", UNSET))

        def _parse_nonce(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        nonce = _parse_nonce(d.pop("nonce", UNSET))

        def _parse_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        index = _parse_index(d.pop("index", UNSET))

        def _parse_proof(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                proof_type_0 = cast(list[str], data)

                return proof_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        proof = _parse_proof(d.pop("proof", UNSET))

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
