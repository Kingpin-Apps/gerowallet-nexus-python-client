from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.output import Output


T = TypeVar("T", bound="BuildUnshieldedTxRequest")


@_attrs_define
class BuildUnshieldedTxRequest:
    """
    Attributes:
        from_address (str):
        public_key_hex (str):
        address_hex (str):
        outputs (list[Output]):
        ttl_ms (int | None | Unset):
        swap_mode (bool | None | Unset):
        swap_amount (None | str | Unset):
    """

    from_address: str
    public_key_hex: str
    address_hex: str
    outputs: list[Output]
    ttl_ms: int | None | Unset = UNSET
    swap_mode: bool | None | Unset = UNSET
    swap_amount: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_address = self.from_address

        public_key_hex = self.public_key_hex

        address_hex = self.address_hex

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        ttl_ms: int | None | Unset
        if isinstance(self.ttl_ms, Unset):
            ttl_ms = UNSET
        else:
            ttl_ms = self.ttl_ms

        swap_mode: bool | None | Unset
        if isinstance(self.swap_mode, Unset):
            swap_mode = UNSET
        else:
            swap_mode = self.swap_mode

        swap_amount: None | str | Unset
        if isinstance(self.swap_amount, Unset):
            swap_amount = UNSET
        else:
            swap_amount = self.swap_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fromAddress": from_address,
                "publicKeyHex": public_key_hex,
                "addressHex": address_hex,
                "outputs": outputs,
            }
        )
        if ttl_ms is not UNSET:
            field_dict["ttlMs"] = ttl_ms
        if swap_mode is not UNSET:
            field_dict["swapMode"] = swap_mode
        if swap_amount is not UNSET:
            field_dict["swapAmount"] = swap_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.output import Output

        d = dict(src_dict)
        from_address = d.pop("fromAddress")

        public_key_hex = d.pop("publicKeyHex")

        address_hex = d.pop("addressHex")

        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = Output.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        def _parse_ttl_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl_ms = _parse_ttl_ms(d.pop("ttlMs", UNSET))

        def _parse_swap_mode(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        swap_mode = _parse_swap_mode(d.pop("swapMode", UNSET))

        def _parse_swap_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        swap_amount = _parse_swap_amount(d.pop("swapAmount", UNSET))

        build_unshielded_tx_request = cls(
            from_address=from_address,
            public_key_hex=public_key_hex,
            address_hex=address_hex,
            outputs=outputs,
            ttl_ms=ttl_ms,
            swap_mode=swap_mode,
            swap_amount=swap_amount,
        )

        build_unshielded_tx_request.additional_properties = d
        return build_unshielded_tx_request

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
