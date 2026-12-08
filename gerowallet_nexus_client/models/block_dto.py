from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vrf_dto import VrfDto


T = TypeVar("T", bound="BlockDto")


@_attrs_define
class BlockDto:
    """
    Attributes:
        time (int | None | Unset):
        height (int | None | Unset):
        number (int | None | Unset):
        hash_ (None | str | Unset):
        slot (int | None | Unset):
        epoch (int | None | Unset):
        era (None | str | Unset):
        epoch_slot (int | None | Unset):
        slot_leader (None | str | Unset):
        size (int | None | Unset):
        tx_count (int | None | Unset):
        output (None | str | Unset):
        fees (None | str | Unset):
        block_vrf (None | str | Unset):
        op_cert (None | str | Unset):
        op_cert_counter (int | None | Unset):
        op_cert_kes_period (int | None | Unset):
        op_cert_sigma (None | str | Unset):
        previous_block (None | str | Unset):
        next_block (None | str | Unset):
        confirmations (int | None | Unset):
        issuer_vkey (None | str | Unset):
        nonce_vrf (None | Unset | VrfDto):
        leader_vrf (None | Unset | VrfDto):
        vrf_result (None | Unset | VrfDto):
        block_body_hash (None | str | Unset):
        protocol_version (None | str | Unset):
    """

    time: int | None | Unset = UNSET
    height: int | None | Unset = UNSET
    number: int | None | Unset = UNSET
    hash_: None | str | Unset = UNSET
    slot: int | None | Unset = UNSET
    epoch: int | None | Unset = UNSET
    era: None | str | Unset = UNSET
    epoch_slot: int | None | Unset = UNSET
    slot_leader: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    tx_count: int | None | Unset = UNSET
    output: None | str | Unset = UNSET
    fees: None | str | Unset = UNSET
    block_vrf: None | str | Unset = UNSET
    op_cert: None | str | Unset = UNSET
    op_cert_counter: int | None | Unset = UNSET
    op_cert_kes_period: int | None | Unset = UNSET
    op_cert_sigma: None | str | Unset = UNSET
    previous_block: None | str | Unset = UNSET
    next_block: None | str | Unset = UNSET
    confirmations: int | None | Unset = UNSET
    issuer_vkey: None | str | Unset = UNSET
    nonce_vrf: None | Unset | VrfDto = UNSET
    leader_vrf: None | Unset | VrfDto = UNSET
    vrf_result: None | Unset | VrfDto = UNSET
    block_body_hash: None | str | Unset = UNSET
    protocol_version: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vrf_dto import VrfDto

        time: int | None | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        else:
            time = self.time

        height: int | None | Unset
        if isinstance(self.height, Unset):
            height = UNSET
        else:
            height = self.height

        number: int | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        slot: int | None | Unset
        if isinstance(self.slot, Unset):
            slot = UNSET
        else:
            slot = self.slot

        epoch: int | None | Unset
        if isinstance(self.epoch, Unset):
            epoch = UNSET
        else:
            epoch = self.epoch

        era: None | str | Unset
        if isinstance(self.era, Unset):
            era = UNSET
        else:
            era = self.era

        epoch_slot: int | None | Unset
        if isinstance(self.epoch_slot, Unset):
            epoch_slot = UNSET
        else:
            epoch_slot = self.epoch_slot

        slot_leader: None | str | Unset
        if isinstance(self.slot_leader, Unset):
            slot_leader = UNSET
        else:
            slot_leader = self.slot_leader

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        tx_count: int | None | Unset
        if isinstance(self.tx_count, Unset):
            tx_count = UNSET
        else:
            tx_count = self.tx_count

        output: None | str | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        else:
            output = self.output

        fees: None | str | Unset
        if isinstance(self.fees, Unset):
            fees = UNSET
        else:
            fees = self.fees

        block_vrf: None | str | Unset
        if isinstance(self.block_vrf, Unset):
            block_vrf = UNSET
        else:
            block_vrf = self.block_vrf

        op_cert: None | str | Unset
        if isinstance(self.op_cert, Unset):
            op_cert = UNSET
        else:
            op_cert = self.op_cert

        op_cert_counter: int | None | Unset
        if isinstance(self.op_cert_counter, Unset):
            op_cert_counter = UNSET
        else:
            op_cert_counter = self.op_cert_counter

        op_cert_kes_period: int | None | Unset
        if isinstance(self.op_cert_kes_period, Unset):
            op_cert_kes_period = UNSET
        else:
            op_cert_kes_period = self.op_cert_kes_period

        op_cert_sigma: None | str | Unset
        if isinstance(self.op_cert_sigma, Unset):
            op_cert_sigma = UNSET
        else:
            op_cert_sigma = self.op_cert_sigma

        previous_block: None | str | Unset
        if isinstance(self.previous_block, Unset):
            previous_block = UNSET
        else:
            previous_block = self.previous_block

        next_block: None | str | Unset
        if isinstance(self.next_block, Unset):
            next_block = UNSET
        else:
            next_block = self.next_block

        confirmations: int | None | Unset
        if isinstance(self.confirmations, Unset):
            confirmations = UNSET
        else:
            confirmations = self.confirmations

        issuer_vkey: None | str | Unset
        if isinstance(self.issuer_vkey, Unset):
            issuer_vkey = UNSET
        else:
            issuer_vkey = self.issuer_vkey

        nonce_vrf: dict[str, Any] | None | Unset
        if isinstance(self.nonce_vrf, Unset):
            nonce_vrf = UNSET
        elif isinstance(self.nonce_vrf, VrfDto):
            nonce_vrf = self.nonce_vrf.to_dict()
        else:
            nonce_vrf = self.nonce_vrf

        leader_vrf: dict[str, Any] | None | Unset
        if isinstance(self.leader_vrf, Unset):
            leader_vrf = UNSET
        elif isinstance(self.leader_vrf, VrfDto):
            leader_vrf = self.leader_vrf.to_dict()
        else:
            leader_vrf = self.leader_vrf

        vrf_result: dict[str, Any] | None | Unset
        if isinstance(self.vrf_result, Unset):
            vrf_result = UNSET
        elif isinstance(self.vrf_result, VrfDto):
            vrf_result = self.vrf_result.to_dict()
        else:
            vrf_result = self.vrf_result

        block_body_hash: None | str | Unset
        if isinstance(self.block_body_hash, Unset):
            block_body_hash = UNSET
        else:
            block_body_hash = self.block_body_hash

        protocol_version: None | str | Unset
        if isinstance(self.protocol_version, Unset):
            protocol_version = UNSET
        else:
            protocol_version = self.protocol_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if height is not UNSET:
            field_dict["height"] = height
        if number is not UNSET:
            field_dict["number"] = number
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if slot is not UNSET:
            field_dict["slot"] = slot
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if era is not UNSET:
            field_dict["era"] = era
        if epoch_slot is not UNSET:
            field_dict["epoch_slot"] = epoch_slot
        if slot_leader is not UNSET:
            field_dict["slot_leader"] = slot_leader
        if size is not UNSET:
            field_dict["size"] = size
        if tx_count is not UNSET:
            field_dict["tx_count"] = tx_count
        if output is not UNSET:
            field_dict["output"] = output
        if fees is not UNSET:
            field_dict["fees"] = fees
        if block_vrf is not UNSET:
            field_dict["block_vrf"] = block_vrf
        if op_cert is not UNSET:
            field_dict["op_cert"] = op_cert
        if op_cert_counter is not UNSET:
            field_dict["op_cert_counter"] = op_cert_counter
        if op_cert_kes_period is not UNSET:
            field_dict["op_cert_kes_period"] = op_cert_kes_period
        if op_cert_sigma is not UNSET:
            field_dict["op_cert_sigma"] = op_cert_sigma
        if previous_block is not UNSET:
            field_dict["previous_block"] = previous_block
        if next_block is not UNSET:
            field_dict["next_block"] = next_block
        if confirmations is not UNSET:
            field_dict["confirmations"] = confirmations
        if issuer_vkey is not UNSET:
            field_dict["issuer_vkey"] = issuer_vkey
        if nonce_vrf is not UNSET:
            field_dict["nonce_vrf"] = nonce_vrf
        if leader_vrf is not UNSET:
            field_dict["leader_vrf"] = leader_vrf
        if vrf_result is not UNSET:
            field_dict["vrf_result"] = vrf_result
        if block_body_hash is not UNSET:
            field_dict["block_body_hash"] = block_body_hash
        if protocol_version is not UNSET:
            field_dict["protocol_version"] = protocol_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vrf_dto import VrfDto

        d = dict(src_dict)

        def _parse_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))

        def _parse_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height = _parse_height(d.pop("height", UNSET))

        def _parse_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))

        def _parse_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        slot = _parse_slot(d.pop("slot", UNSET))

        def _parse_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch = _parse_epoch(d.pop("epoch", UNSET))

        def _parse_era(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        era = _parse_era(d.pop("era", UNSET))

        def _parse_epoch_slot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        epoch_slot = _parse_epoch_slot(d.pop("epoch_slot", UNSET))

        def _parse_slot_leader(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slot_leader = _parse_slot_leader(d.pop("slot_leader", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_tx_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_count = _parse_tx_count(d.pop("tx_count", UNSET))

        def _parse_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        def _parse_fees(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fees = _parse_fees(d.pop("fees", UNSET))

        def _parse_block_vrf(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_vrf = _parse_block_vrf(d.pop("block_vrf", UNSET))

        def _parse_op_cert(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        op_cert = _parse_op_cert(d.pop("op_cert", UNSET))

        def _parse_op_cert_counter(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        op_cert_counter = _parse_op_cert_counter(d.pop("op_cert_counter", UNSET))

        def _parse_op_cert_kes_period(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        op_cert_kes_period = _parse_op_cert_kes_period(d.pop("op_cert_kes_period", UNSET))

        def _parse_op_cert_sigma(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        op_cert_sigma = _parse_op_cert_sigma(d.pop("op_cert_sigma", UNSET))

        def _parse_previous_block(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_block = _parse_previous_block(d.pop("previous_block", UNSET))

        def _parse_next_block(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_block = _parse_next_block(d.pop("next_block", UNSET))

        def _parse_confirmations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        confirmations = _parse_confirmations(d.pop("confirmations", UNSET))

        def _parse_issuer_vkey(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer_vkey = _parse_issuer_vkey(d.pop("issuer_vkey", UNSET))

        def _parse_nonce_vrf(data: object) -> None | Unset | VrfDto:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                nonce_vrf_type_0 = VrfDto.from_dict(data)

                return nonce_vrf_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VrfDto, data)

        nonce_vrf = _parse_nonce_vrf(d.pop("nonce_vrf", UNSET))

        def _parse_leader_vrf(data: object) -> None | Unset | VrfDto:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                leader_vrf_type_0 = VrfDto.from_dict(data)

                return leader_vrf_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VrfDto, data)

        leader_vrf = _parse_leader_vrf(d.pop("leader_vrf", UNSET))

        def _parse_vrf_result(data: object) -> None | Unset | VrfDto:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                vrf_result_type_0 = VrfDto.from_dict(data)

                return vrf_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VrfDto, data)

        vrf_result = _parse_vrf_result(d.pop("vrf_result", UNSET))

        def _parse_block_body_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        block_body_hash = _parse_block_body_hash(d.pop("block_body_hash", UNSET))

        def _parse_protocol_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        protocol_version = _parse_protocol_version(d.pop("protocol_version", UNSET))

        block_dto = cls(
            time=time,
            height=height,
            number=number,
            hash_=hash_,
            slot=slot,
            epoch=epoch,
            era=era,
            epoch_slot=epoch_slot,
            slot_leader=slot_leader,
            size=size,
            tx_count=tx_count,
            output=output,
            fees=fees,
            block_vrf=block_vrf,
            op_cert=op_cert,
            op_cert_counter=op_cert_counter,
            op_cert_kes_period=op_cert_kes_period,
            op_cert_sigma=op_cert_sigma,
            previous_block=previous_block,
            next_block=next_block,
            confirmations=confirmations,
            issuer_vkey=issuer_vkey,
            nonce_vrf=nonce_vrf,
            leader_vrf=leader_vrf,
            vrf_result=vrf_result,
            block_body_hash=block_body_hash,
            protocol_version=protocol_version,
        )

        block_dto.additional_properties = d
        return block_dto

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
