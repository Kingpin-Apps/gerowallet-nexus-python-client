from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_to_sign import SegmentToSign


T = TypeVar("T", bound="BuildUnshieldedTxResponse")


@_attrs_define
class BuildUnshieldedTxResponse:
    """
    Attributes:
        unproven_tx_hex (None | str | Unset):
        tx_hash (None | str | Unset):
        segments_to_sign (list[SegmentToSign] | None | Unset):
    """

    unproven_tx_hex: None | str | Unset = UNSET
    tx_hash: None | str | Unset = UNSET
    segments_to_sign: list[SegmentToSign] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unproven_tx_hex: None | str | Unset
        if isinstance(self.unproven_tx_hex, Unset):
            unproven_tx_hex = UNSET
        else:
            unproven_tx_hex = self.unproven_tx_hex

        tx_hash: None | str | Unset
        if isinstance(self.tx_hash, Unset):
            tx_hash = UNSET
        else:
            tx_hash = self.tx_hash

        segments_to_sign: list[dict[str, Any]] | None | Unset
        if isinstance(self.segments_to_sign, Unset):
            segments_to_sign = UNSET
        elif isinstance(self.segments_to_sign, list):
            segments_to_sign = []
            for segments_to_sign_type_0_item_data in self.segments_to_sign:
                segments_to_sign_type_0_item = segments_to_sign_type_0_item_data.to_dict()
                segments_to_sign.append(segments_to_sign_type_0_item)

        else:
            segments_to_sign = self.segments_to_sign

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unproven_tx_hex is not UNSET:
            field_dict["unprovenTxHex"] = unproven_tx_hex
        if tx_hash is not UNSET:
            field_dict["txHash"] = tx_hash
        if segments_to_sign is not UNSET:
            field_dict["segmentsToSign"] = segments_to_sign

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.segment_to_sign import SegmentToSign

        d = dict(src_dict)

        def _parse_unproven_tx_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unproven_tx_hex = _parse_unproven_tx_hex(d.pop("unprovenTxHex", UNSET))

        def _parse_tx_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tx_hash = _parse_tx_hash(d.pop("txHash", UNSET))

        def _parse_segments_to_sign(data: object) -> list[SegmentToSign] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segments_to_sign_type_0 = []
                _segments_to_sign_type_0 = data
                for segments_to_sign_type_0_item_data in _segments_to_sign_type_0:
                    segments_to_sign_type_0_item = SegmentToSign.from_dict(segments_to_sign_type_0_item_data)

                    segments_to_sign_type_0.append(segments_to_sign_type_0_item)

                return segments_to_sign_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SegmentToSign] | None | Unset, data)

        segments_to_sign = _parse_segments_to_sign(d.pop("segmentsToSign", UNSET))

        build_unshielded_tx_response = cls(
            unproven_tx_hex=unproven_tx_hex,
            tx_hash=tx_hash,
            segments_to_sign=segments_to_sign,
        )

        build_unshielded_tx_response.additional_properties = d
        return build_unshielded_tx_response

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
