from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.protocol_params_dto_cost_models_raw_type_0 import ProtocolParamsDtoCostModelsRawType0
    from ..models.protocol_params_dto_cost_models_type_0 import ProtocolParamsDtoCostModelsType0


T = TypeVar("T", bound="ProtocolParamsDto")


@_attrs_define
class ProtocolParamsDto:
    """
    Attributes:
        min_fee_a (int | None | Unset):
        min_fee_b (int | None | Unset):
        max_block_size (int | None | Unset):
        max_tx_size (int | None | Unset):
        max_block_header_size (int | None | Unset):
        key_deposit (None | str | Unset):
        pool_deposit (None | str | Unset):
        a0 (float | None | Unset):
        rho (float | None | Unset):
        tau (float | None | Unset):
        decentralisation_param (float | None | Unset):
        extra_entropy (None | str | Unset):
        protocol_major_ver (int | None | Unset):
        protocol_minor_ver (int | None | Unset):
        min_utxo (None | str | Unset):
        min_pool_cost (None | str | Unset):
        nonce (None | str | Unset):
        cost_models (None | ProtocolParamsDtoCostModelsType0 | Unset): Plutus cost models per language, keyed by
            position ("0", "1", ...) in ledger order. Prefer costModelsRaw, which carries the same values as ordered arrays
            and cannot be misread by a client that sorts the keys as text.
        price_mem (float | None | Unset):
        price_step (float | None | Unset):
        max_tx_ex_mem (None | str | Unset):
        max_tx_ex_steps (None | str | Unset):
        max_block_ex_mem (None | str | Unset):
        max_block_ex_steps (None | str | Unset):
        max_val_size (None | str | Unset):
        collateral_percent (float | None | Unset):
        max_collateral_inputs (int | None | Unset):
        coins_per_utxo_size (None | str | Unset):
        pvt_motion_no_confidence (float | None | Unset):
        pvt_committee_normal (float | None | Unset):
        pvt_committee_no_confidence (float | None | Unset):
        pvt_hard_fork_initiation (float | None | Unset):
        pvt_pp_security_group (float | None | Unset):
        dvt_motion_no_confidence (float | None | Unset):
        dvt_committee_normal (float | None | Unset):
        dvt_committee_no_confidence (float | None | Unset):
        dvt_update_to_constitution (float | None | Unset):
        dvt_hard_fork_initiation (float | None | Unset):
        dvt_pp_network_group (float | None | Unset):
        dvt_pp_economic_group (float | None | Unset):
        dvt_pp_technical_group (float | None | Unset):
        dvt_pp_gov_group (float | None | Unset):
        dvt_treasury_withdrawal (float | None | Unset):
        committee_min_size (int | None | Unset):
        committee_max_term_length (int | None | Unset):
        gov_action_lifetime (int | None | Unset):
        gov_action_deposit (int | None | Unset):
        drep_deposit (int | None | Unset):
        drep_activity (int | None | Unset):
        min_fee_ref_script_cost_per_byte (float | None | Unset):
        emax (int | None | Unset):
        nopt (int | None | Unset):
        cost_models_raw (None | ProtocolParamsDtoCostModelsRawType0 | Unset): Plutus cost models per language as ordered
            arrays — the form the node, Ogmios, Koios and transaction builders use. Pass these to any builder that computes
            a script integrity hash (Mesh's network parameter takes number[][]); letting a builder fall back to its own
            bundled cost models is a common cause of a transaction the node then rejects for a mismatched hash. Null when
            the upstream keys do not form a complete 0..n-1 index set, since an array in the wrong order would cause that
            same rejection rather than an obvious error.
    """

    min_fee_a: int | None | Unset = UNSET
    min_fee_b: int | None | Unset = UNSET
    max_block_size: int | None | Unset = UNSET
    max_tx_size: int | None | Unset = UNSET
    max_block_header_size: int | None | Unset = UNSET
    key_deposit: None | str | Unset = UNSET
    pool_deposit: None | str | Unset = UNSET
    a0: float | None | Unset = UNSET
    rho: float | None | Unset = UNSET
    tau: float | None | Unset = UNSET
    decentralisation_param: float | None | Unset = UNSET
    extra_entropy: None | str | Unset = UNSET
    protocol_major_ver: int | None | Unset = UNSET
    protocol_minor_ver: int | None | Unset = UNSET
    min_utxo: None | str | Unset = UNSET
    min_pool_cost: None | str | Unset = UNSET
    nonce: None | str | Unset = UNSET
    cost_models: None | ProtocolParamsDtoCostModelsType0 | Unset = UNSET
    price_mem: float | None | Unset = UNSET
    price_step: float | None | Unset = UNSET
    max_tx_ex_mem: None | str | Unset = UNSET
    max_tx_ex_steps: None | str | Unset = UNSET
    max_block_ex_mem: None | str | Unset = UNSET
    max_block_ex_steps: None | str | Unset = UNSET
    max_val_size: None | str | Unset = UNSET
    collateral_percent: float | None | Unset = UNSET
    max_collateral_inputs: int | None | Unset = UNSET
    coins_per_utxo_size: None | str | Unset = UNSET
    pvt_motion_no_confidence: float | None | Unset = UNSET
    pvt_committee_normal: float | None | Unset = UNSET
    pvt_committee_no_confidence: float | None | Unset = UNSET
    pvt_hard_fork_initiation: float | None | Unset = UNSET
    pvt_pp_security_group: float | None | Unset = UNSET
    dvt_motion_no_confidence: float | None | Unset = UNSET
    dvt_committee_normal: float | None | Unset = UNSET
    dvt_committee_no_confidence: float | None | Unset = UNSET
    dvt_update_to_constitution: float | None | Unset = UNSET
    dvt_hard_fork_initiation: float | None | Unset = UNSET
    dvt_pp_network_group: float | None | Unset = UNSET
    dvt_pp_economic_group: float | None | Unset = UNSET
    dvt_pp_technical_group: float | None | Unset = UNSET
    dvt_pp_gov_group: float | None | Unset = UNSET
    dvt_treasury_withdrawal: float | None | Unset = UNSET
    committee_min_size: int | None | Unset = UNSET
    committee_max_term_length: int | None | Unset = UNSET
    gov_action_lifetime: int | None | Unset = UNSET
    gov_action_deposit: int | None | Unset = UNSET
    drep_deposit: int | None | Unset = UNSET
    drep_activity: int | None | Unset = UNSET
    min_fee_ref_script_cost_per_byte: float | None | Unset = UNSET
    emax: int | None | Unset = UNSET
    nopt: int | None | Unset = UNSET
    cost_models_raw: None | ProtocolParamsDtoCostModelsRawType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.protocol_params_dto_cost_models_raw_type_0 import ProtocolParamsDtoCostModelsRawType0
        from ..models.protocol_params_dto_cost_models_type_0 import ProtocolParamsDtoCostModelsType0

        min_fee_a: int | None | Unset
        if isinstance(self.min_fee_a, Unset):
            min_fee_a = UNSET
        else:
            min_fee_a = self.min_fee_a

        min_fee_b: int | None | Unset
        if isinstance(self.min_fee_b, Unset):
            min_fee_b = UNSET
        else:
            min_fee_b = self.min_fee_b

        max_block_size: int | None | Unset
        if isinstance(self.max_block_size, Unset):
            max_block_size = UNSET
        else:
            max_block_size = self.max_block_size

        max_tx_size: int | None | Unset
        if isinstance(self.max_tx_size, Unset):
            max_tx_size = UNSET
        else:
            max_tx_size = self.max_tx_size

        max_block_header_size: int | None | Unset
        if isinstance(self.max_block_header_size, Unset):
            max_block_header_size = UNSET
        else:
            max_block_header_size = self.max_block_header_size

        key_deposit: None | str | Unset
        if isinstance(self.key_deposit, Unset):
            key_deposit = UNSET
        else:
            key_deposit = self.key_deposit

        pool_deposit: None | str | Unset
        if isinstance(self.pool_deposit, Unset):
            pool_deposit = UNSET
        else:
            pool_deposit = self.pool_deposit

        a0: float | None | Unset
        if isinstance(self.a0, Unset):
            a0 = UNSET
        else:
            a0 = self.a0

        rho: float | None | Unset
        if isinstance(self.rho, Unset):
            rho = UNSET
        else:
            rho = self.rho

        tau: float | None | Unset
        if isinstance(self.tau, Unset):
            tau = UNSET
        else:
            tau = self.tau

        decentralisation_param: float | None | Unset
        if isinstance(self.decentralisation_param, Unset):
            decentralisation_param = UNSET
        else:
            decentralisation_param = self.decentralisation_param

        extra_entropy: None | str | Unset
        if isinstance(self.extra_entropy, Unset):
            extra_entropy = UNSET
        else:
            extra_entropy = self.extra_entropy

        protocol_major_ver: int | None | Unset
        if isinstance(self.protocol_major_ver, Unset):
            protocol_major_ver = UNSET
        else:
            protocol_major_ver = self.protocol_major_ver

        protocol_minor_ver: int | None | Unset
        if isinstance(self.protocol_minor_ver, Unset):
            protocol_minor_ver = UNSET
        else:
            protocol_minor_ver = self.protocol_minor_ver

        min_utxo: None | str | Unset
        if isinstance(self.min_utxo, Unset):
            min_utxo = UNSET
        else:
            min_utxo = self.min_utxo

        min_pool_cost: None | str | Unset
        if isinstance(self.min_pool_cost, Unset):
            min_pool_cost = UNSET
        else:
            min_pool_cost = self.min_pool_cost

        nonce: None | str | Unset
        if isinstance(self.nonce, Unset):
            nonce = UNSET
        else:
            nonce = self.nonce

        cost_models: dict[str, Any] | None | Unset
        if isinstance(self.cost_models, Unset):
            cost_models = UNSET
        elif isinstance(self.cost_models, ProtocolParamsDtoCostModelsType0):
            cost_models = self.cost_models.to_dict()
        else:
            cost_models = self.cost_models

        price_mem: float | None | Unset
        if isinstance(self.price_mem, Unset):
            price_mem = UNSET
        else:
            price_mem = self.price_mem

        price_step: float | None | Unset
        if isinstance(self.price_step, Unset):
            price_step = UNSET
        else:
            price_step = self.price_step

        max_tx_ex_mem: None | str | Unset
        if isinstance(self.max_tx_ex_mem, Unset):
            max_tx_ex_mem = UNSET
        else:
            max_tx_ex_mem = self.max_tx_ex_mem

        max_tx_ex_steps: None | str | Unset
        if isinstance(self.max_tx_ex_steps, Unset):
            max_tx_ex_steps = UNSET
        else:
            max_tx_ex_steps = self.max_tx_ex_steps

        max_block_ex_mem: None | str | Unset
        if isinstance(self.max_block_ex_mem, Unset):
            max_block_ex_mem = UNSET
        else:
            max_block_ex_mem = self.max_block_ex_mem

        max_block_ex_steps: None | str | Unset
        if isinstance(self.max_block_ex_steps, Unset):
            max_block_ex_steps = UNSET
        else:
            max_block_ex_steps = self.max_block_ex_steps

        max_val_size: None | str | Unset
        if isinstance(self.max_val_size, Unset):
            max_val_size = UNSET
        else:
            max_val_size = self.max_val_size

        collateral_percent: float | None | Unset
        if isinstance(self.collateral_percent, Unset):
            collateral_percent = UNSET
        else:
            collateral_percent = self.collateral_percent

        max_collateral_inputs: int | None | Unset
        if isinstance(self.max_collateral_inputs, Unset):
            max_collateral_inputs = UNSET
        else:
            max_collateral_inputs = self.max_collateral_inputs

        coins_per_utxo_size: None | str | Unset
        if isinstance(self.coins_per_utxo_size, Unset):
            coins_per_utxo_size = UNSET
        else:
            coins_per_utxo_size = self.coins_per_utxo_size

        pvt_motion_no_confidence: float | None | Unset
        if isinstance(self.pvt_motion_no_confidence, Unset):
            pvt_motion_no_confidence = UNSET
        else:
            pvt_motion_no_confidence = self.pvt_motion_no_confidence

        pvt_committee_normal: float | None | Unset
        if isinstance(self.pvt_committee_normal, Unset):
            pvt_committee_normal = UNSET
        else:
            pvt_committee_normal = self.pvt_committee_normal

        pvt_committee_no_confidence: float | None | Unset
        if isinstance(self.pvt_committee_no_confidence, Unset):
            pvt_committee_no_confidence = UNSET
        else:
            pvt_committee_no_confidence = self.pvt_committee_no_confidence

        pvt_hard_fork_initiation: float | None | Unset
        if isinstance(self.pvt_hard_fork_initiation, Unset):
            pvt_hard_fork_initiation = UNSET
        else:
            pvt_hard_fork_initiation = self.pvt_hard_fork_initiation

        pvt_pp_security_group: float | None | Unset
        if isinstance(self.pvt_pp_security_group, Unset):
            pvt_pp_security_group = UNSET
        else:
            pvt_pp_security_group = self.pvt_pp_security_group

        dvt_motion_no_confidence: float | None | Unset
        if isinstance(self.dvt_motion_no_confidence, Unset):
            dvt_motion_no_confidence = UNSET
        else:
            dvt_motion_no_confidence = self.dvt_motion_no_confidence

        dvt_committee_normal: float | None | Unset
        if isinstance(self.dvt_committee_normal, Unset):
            dvt_committee_normal = UNSET
        else:
            dvt_committee_normal = self.dvt_committee_normal

        dvt_committee_no_confidence: float | None | Unset
        if isinstance(self.dvt_committee_no_confidence, Unset):
            dvt_committee_no_confidence = UNSET
        else:
            dvt_committee_no_confidence = self.dvt_committee_no_confidence

        dvt_update_to_constitution: float | None | Unset
        if isinstance(self.dvt_update_to_constitution, Unset):
            dvt_update_to_constitution = UNSET
        else:
            dvt_update_to_constitution = self.dvt_update_to_constitution

        dvt_hard_fork_initiation: float | None | Unset
        if isinstance(self.dvt_hard_fork_initiation, Unset):
            dvt_hard_fork_initiation = UNSET
        else:
            dvt_hard_fork_initiation = self.dvt_hard_fork_initiation

        dvt_pp_network_group: float | None | Unset
        if isinstance(self.dvt_pp_network_group, Unset):
            dvt_pp_network_group = UNSET
        else:
            dvt_pp_network_group = self.dvt_pp_network_group

        dvt_pp_economic_group: float | None | Unset
        if isinstance(self.dvt_pp_economic_group, Unset):
            dvt_pp_economic_group = UNSET
        else:
            dvt_pp_economic_group = self.dvt_pp_economic_group

        dvt_pp_technical_group: float | None | Unset
        if isinstance(self.dvt_pp_technical_group, Unset):
            dvt_pp_technical_group = UNSET
        else:
            dvt_pp_technical_group = self.dvt_pp_technical_group

        dvt_pp_gov_group: float | None | Unset
        if isinstance(self.dvt_pp_gov_group, Unset):
            dvt_pp_gov_group = UNSET
        else:
            dvt_pp_gov_group = self.dvt_pp_gov_group

        dvt_treasury_withdrawal: float | None | Unset
        if isinstance(self.dvt_treasury_withdrawal, Unset):
            dvt_treasury_withdrawal = UNSET
        else:
            dvt_treasury_withdrawal = self.dvt_treasury_withdrawal

        committee_min_size: int | None | Unset
        if isinstance(self.committee_min_size, Unset):
            committee_min_size = UNSET
        else:
            committee_min_size = self.committee_min_size

        committee_max_term_length: int | None | Unset
        if isinstance(self.committee_max_term_length, Unset):
            committee_max_term_length = UNSET
        else:
            committee_max_term_length = self.committee_max_term_length

        gov_action_lifetime: int | None | Unset
        if isinstance(self.gov_action_lifetime, Unset):
            gov_action_lifetime = UNSET
        else:
            gov_action_lifetime = self.gov_action_lifetime

        gov_action_deposit: int | None | Unset
        if isinstance(self.gov_action_deposit, Unset):
            gov_action_deposit = UNSET
        else:
            gov_action_deposit = self.gov_action_deposit

        drep_deposit: int | None | Unset
        if isinstance(self.drep_deposit, Unset):
            drep_deposit = UNSET
        else:
            drep_deposit = self.drep_deposit

        drep_activity: int | None | Unset
        if isinstance(self.drep_activity, Unset):
            drep_activity = UNSET
        else:
            drep_activity = self.drep_activity

        min_fee_ref_script_cost_per_byte: float | None | Unset
        if isinstance(self.min_fee_ref_script_cost_per_byte, Unset):
            min_fee_ref_script_cost_per_byte = UNSET
        else:
            min_fee_ref_script_cost_per_byte = self.min_fee_ref_script_cost_per_byte

        emax: int | None | Unset
        if isinstance(self.emax, Unset):
            emax = UNSET
        else:
            emax = self.emax

        nopt: int | None | Unset
        if isinstance(self.nopt, Unset):
            nopt = UNSET
        else:
            nopt = self.nopt

        cost_models_raw: dict[str, Any] | None | Unset
        if isinstance(self.cost_models_raw, Unset):
            cost_models_raw = UNSET
        elif isinstance(self.cost_models_raw, ProtocolParamsDtoCostModelsRawType0):
            cost_models_raw = self.cost_models_raw.to_dict()
        else:
            cost_models_raw = self.cost_models_raw

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if min_fee_a is not UNSET:
            field_dict["minFeeA"] = min_fee_a
        if min_fee_b is not UNSET:
            field_dict["minFeeB"] = min_fee_b
        if max_block_size is not UNSET:
            field_dict["maxBlockSize"] = max_block_size
        if max_tx_size is not UNSET:
            field_dict["maxTxSize"] = max_tx_size
        if max_block_header_size is not UNSET:
            field_dict["maxBlockHeaderSize"] = max_block_header_size
        if key_deposit is not UNSET:
            field_dict["keyDeposit"] = key_deposit
        if pool_deposit is not UNSET:
            field_dict["poolDeposit"] = pool_deposit
        if a0 is not UNSET:
            field_dict["a0"] = a0
        if rho is not UNSET:
            field_dict["rho"] = rho
        if tau is not UNSET:
            field_dict["tau"] = tau
        if decentralisation_param is not UNSET:
            field_dict["decentralisationParam"] = decentralisation_param
        if extra_entropy is not UNSET:
            field_dict["extraEntropy"] = extra_entropy
        if protocol_major_ver is not UNSET:
            field_dict["protocolMajorVer"] = protocol_major_ver
        if protocol_minor_ver is not UNSET:
            field_dict["protocolMinorVer"] = protocol_minor_ver
        if min_utxo is not UNSET:
            field_dict["minUtxo"] = min_utxo
        if min_pool_cost is not UNSET:
            field_dict["minPoolCost"] = min_pool_cost
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if cost_models is not UNSET:
            field_dict["costModels"] = cost_models
        if price_mem is not UNSET:
            field_dict["priceMem"] = price_mem
        if price_step is not UNSET:
            field_dict["priceStep"] = price_step
        if max_tx_ex_mem is not UNSET:
            field_dict["maxTxExMem"] = max_tx_ex_mem
        if max_tx_ex_steps is not UNSET:
            field_dict["maxTxExSteps"] = max_tx_ex_steps
        if max_block_ex_mem is not UNSET:
            field_dict["maxBlockExMem"] = max_block_ex_mem
        if max_block_ex_steps is not UNSET:
            field_dict["maxBlockExSteps"] = max_block_ex_steps
        if max_val_size is not UNSET:
            field_dict["maxValSize"] = max_val_size
        if collateral_percent is not UNSET:
            field_dict["collateralPercent"] = collateral_percent
        if max_collateral_inputs is not UNSET:
            field_dict["maxCollateralInputs"] = max_collateral_inputs
        if coins_per_utxo_size is not UNSET:
            field_dict["coinsPerUtxoSize"] = coins_per_utxo_size
        if pvt_motion_no_confidence is not UNSET:
            field_dict["pvtMotionNoConfidence"] = pvt_motion_no_confidence
        if pvt_committee_normal is not UNSET:
            field_dict["pvtCommitteeNormal"] = pvt_committee_normal
        if pvt_committee_no_confidence is not UNSET:
            field_dict["pvtCommitteeNoConfidence"] = pvt_committee_no_confidence
        if pvt_hard_fork_initiation is not UNSET:
            field_dict["pvtHardForkInitiation"] = pvt_hard_fork_initiation
        if pvt_pp_security_group is not UNSET:
            field_dict["pvtPPSecurityGroup"] = pvt_pp_security_group
        if dvt_motion_no_confidence is not UNSET:
            field_dict["dvtMotionNoConfidence"] = dvt_motion_no_confidence
        if dvt_committee_normal is not UNSET:
            field_dict["dvtCommitteeNormal"] = dvt_committee_normal
        if dvt_committee_no_confidence is not UNSET:
            field_dict["dvtCommitteeNoConfidence"] = dvt_committee_no_confidence
        if dvt_update_to_constitution is not UNSET:
            field_dict["dvtUpdateToConstitution"] = dvt_update_to_constitution
        if dvt_hard_fork_initiation is not UNSET:
            field_dict["dvtHardForkInitiation"] = dvt_hard_fork_initiation
        if dvt_pp_network_group is not UNSET:
            field_dict["dvtPPNetworkGroup"] = dvt_pp_network_group
        if dvt_pp_economic_group is not UNSET:
            field_dict["dvtPPEconomicGroup"] = dvt_pp_economic_group
        if dvt_pp_technical_group is not UNSET:
            field_dict["dvtPPTechnicalGroup"] = dvt_pp_technical_group
        if dvt_pp_gov_group is not UNSET:
            field_dict["dvtPPGovGroup"] = dvt_pp_gov_group
        if dvt_treasury_withdrawal is not UNSET:
            field_dict["dvtTreasuryWithdrawal"] = dvt_treasury_withdrawal
        if committee_min_size is not UNSET:
            field_dict["committeeMinSize"] = committee_min_size
        if committee_max_term_length is not UNSET:
            field_dict["committeeMaxTermLength"] = committee_max_term_length
        if gov_action_lifetime is not UNSET:
            field_dict["govActionLifetime"] = gov_action_lifetime
        if gov_action_deposit is not UNSET:
            field_dict["govActionDeposit"] = gov_action_deposit
        if drep_deposit is not UNSET:
            field_dict["drepDeposit"] = drep_deposit
        if drep_activity is not UNSET:
            field_dict["drepActivity"] = drep_activity
        if min_fee_ref_script_cost_per_byte is not UNSET:
            field_dict["minFeeRefScriptCostPerByte"] = min_fee_ref_script_cost_per_byte
        if emax is not UNSET:
            field_dict["emax"] = emax
        if nopt is not UNSET:
            field_dict["nopt"] = nopt
        if cost_models_raw is not UNSET:
            field_dict["costModelsRaw"] = cost_models_raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.protocol_params_dto_cost_models_raw_type_0 import ProtocolParamsDtoCostModelsRawType0
        from ..models.protocol_params_dto_cost_models_type_0 import ProtocolParamsDtoCostModelsType0

        d = dict(src_dict)

        def _parse_min_fee_a(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_fee_a = _parse_min_fee_a(d.pop("minFeeA", UNSET))

        def _parse_min_fee_b(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_fee_b = _parse_min_fee_b(d.pop("minFeeB", UNSET))

        def _parse_max_block_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_block_size = _parse_max_block_size(d.pop("maxBlockSize", UNSET))

        def _parse_max_tx_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_tx_size = _parse_max_tx_size(d.pop("maxTxSize", UNSET))

        def _parse_max_block_header_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_block_header_size = _parse_max_block_header_size(d.pop("maxBlockHeaderSize", UNSET))

        def _parse_key_deposit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_deposit = _parse_key_deposit(d.pop("keyDeposit", UNSET))

        def _parse_pool_deposit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pool_deposit = _parse_pool_deposit(d.pop("poolDeposit", UNSET))

        def _parse_a0(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        a0 = _parse_a0(d.pop("a0", UNSET))

        def _parse_rho(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rho = _parse_rho(d.pop("rho", UNSET))

        def _parse_tau(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tau = _parse_tau(d.pop("tau", UNSET))

        def _parse_decentralisation_param(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        decentralisation_param = _parse_decentralisation_param(d.pop("decentralisationParam", UNSET))

        def _parse_extra_entropy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extra_entropy = _parse_extra_entropy(d.pop("extraEntropy", UNSET))

        def _parse_protocol_major_ver(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        protocol_major_ver = _parse_protocol_major_ver(d.pop("protocolMajorVer", UNSET))

        def _parse_protocol_minor_ver(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        protocol_minor_ver = _parse_protocol_minor_ver(d.pop("protocolMinorVer", UNSET))

        def _parse_min_utxo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        min_utxo = _parse_min_utxo(d.pop("minUtxo", UNSET))

        def _parse_min_pool_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        min_pool_cost = _parse_min_pool_cost(d.pop("minPoolCost", UNSET))

        def _parse_nonce(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nonce = _parse_nonce(d.pop("nonce", UNSET))

        def _parse_cost_models(data: object) -> None | ProtocolParamsDtoCostModelsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_models_type_0 = ProtocolParamsDtoCostModelsType0.from_dict(data)

                return cost_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProtocolParamsDtoCostModelsType0 | Unset, data)

        cost_models = _parse_cost_models(d.pop("costModels", UNSET))

        def _parse_price_mem(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_mem = _parse_price_mem(d.pop("priceMem", UNSET))

        def _parse_price_step(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_step = _parse_price_step(d.pop("priceStep", UNSET))

        def _parse_max_tx_ex_mem(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_tx_ex_mem = _parse_max_tx_ex_mem(d.pop("maxTxExMem", UNSET))

        def _parse_max_tx_ex_steps(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_tx_ex_steps = _parse_max_tx_ex_steps(d.pop("maxTxExSteps", UNSET))

        def _parse_max_block_ex_mem(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_block_ex_mem = _parse_max_block_ex_mem(d.pop("maxBlockExMem", UNSET))

        def _parse_max_block_ex_steps(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_block_ex_steps = _parse_max_block_ex_steps(d.pop("maxBlockExSteps", UNSET))

        def _parse_max_val_size(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_val_size = _parse_max_val_size(d.pop("maxValSize", UNSET))

        def _parse_collateral_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        collateral_percent = _parse_collateral_percent(d.pop("collateralPercent", UNSET))

        def _parse_max_collateral_inputs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_collateral_inputs = _parse_max_collateral_inputs(d.pop("maxCollateralInputs", UNSET))

        def _parse_coins_per_utxo_size(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        coins_per_utxo_size = _parse_coins_per_utxo_size(d.pop("coinsPerUtxoSize", UNSET))

        def _parse_pvt_motion_no_confidence(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pvt_motion_no_confidence = _parse_pvt_motion_no_confidence(d.pop("pvtMotionNoConfidence", UNSET))

        def _parse_pvt_committee_normal(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pvt_committee_normal = _parse_pvt_committee_normal(d.pop("pvtCommitteeNormal", UNSET))

        def _parse_pvt_committee_no_confidence(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pvt_committee_no_confidence = _parse_pvt_committee_no_confidence(d.pop("pvtCommitteeNoConfidence", UNSET))

        def _parse_pvt_hard_fork_initiation(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pvt_hard_fork_initiation = _parse_pvt_hard_fork_initiation(d.pop("pvtHardForkInitiation", UNSET))

        def _parse_pvt_pp_security_group(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pvt_pp_security_group = _parse_pvt_pp_security_group(d.pop("pvtPPSecurityGroup", UNSET))

        def _parse_dvt_motion_no_confidence(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_motion_no_confidence = _parse_dvt_motion_no_confidence(d.pop("dvtMotionNoConfidence", UNSET))

        def _parse_dvt_committee_normal(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_committee_normal = _parse_dvt_committee_normal(d.pop("dvtCommitteeNormal", UNSET))

        def _parse_dvt_committee_no_confidence(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_committee_no_confidence = _parse_dvt_committee_no_confidence(d.pop("dvtCommitteeNoConfidence", UNSET))

        def _parse_dvt_update_to_constitution(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_update_to_constitution = _parse_dvt_update_to_constitution(d.pop("dvtUpdateToConstitution", UNSET))

        def _parse_dvt_hard_fork_initiation(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_hard_fork_initiation = _parse_dvt_hard_fork_initiation(d.pop("dvtHardForkInitiation", UNSET))

        def _parse_dvt_pp_network_group(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_pp_network_group = _parse_dvt_pp_network_group(d.pop("dvtPPNetworkGroup", UNSET))

        def _parse_dvt_pp_economic_group(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_pp_economic_group = _parse_dvt_pp_economic_group(d.pop("dvtPPEconomicGroup", UNSET))

        def _parse_dvt_pp_technical_group(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_pp_technical_group = _parse_dvt_pp_technical_group(d.pop("dvtPPTechnicalGroup", UNSET))

        def _parse_dvt_pp_gov_group(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_pp_gov_group = _parse_dvt_pp_gov_group(d.pop("dvtPPGovGroup", UNSET))

        def _parse_dvt_treasury_withdrawal(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        dvt_treasury_withdrawal = _parse_dvt_treasury_withdrawal(d.pop("dvtTreasuryWithdrawal", UNSET))

        def _parse_committee_min_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        committee_min_size = _parse_committee_min_size(d.pop("committeeMinSize", UNSET))

        def _parse_committee_max_term_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        committee_max_term_length = _parse_committee_max_term_length(d.pop("committeeMaxTermLength", UNSET))

        def _parse_gov_action_lifetime(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gov_action_lifetime = _parse_gov_action_lifetime(d.pop("govActionLifetime", UNSET))

        def _parse_gov_action_deposit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gov_action_deposit = _parse_gov_action_deposit(d.pop("govActionDeposit", UNSET))

        def _parse_drep_deposit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        drep_deposit = _parse_drep_deposit(d.pop("drepDeposit", UNSET))

        def _parse_drep_activity(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        drep_activity = _parse_drep_activity(d.pop("drepActivity", UNSET))

        def _parse_min_fee_ref_script_cost_per_byte(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_fee_ref_script_cost_per_byte = _parse_min_fee_ref_script_cost_per_byte(
            d.pop("minFeeRefScriptCostPerByte", UNSET)
        )

        def _parse_emax(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        emax = _parse_emax(d.pop("emax", UNSET))

        def _parse_nopt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        nopt = _parse_nopt(d.pop("nopt", UNSET))

        def _parse_cost_models_raw(data: object) -> None | ProtocolParamsDtoCostModelsRawType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_models_raw_type_0 = ProtocolParamsDtoCostModelsRawType0.from_dict(data)

                return cost_models_raw_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProtocolParamsDtoCostModelsRawType0 | Unset, data)

        cost_models_raw = _parse_cost_models_raw(d.pop("costModelsRaw", UNSET))

        protocol_params_dto = cls(
            min_fee_a=min_fee_a,
            min_fee_b=min_fee_b,
            max_block_size=max_block_size,
            max_tx_size=max_tx_size,
            max_block_header_size=max_block_header_size,
            key_deposit=key_deposit,
            pool_deposit=pool_deposit,
            a0=a0,
            rho=rho,
            tau=tau,
            decentralisation_param=decentralisation_param,
            extra_entropy=extra_entropy,
            protocol_major_ver=protocol_major_ver,
            protocol_minor_ver=protocol_minor_ver,
            min_utxo=min_utxo,
            min_pool_cost=min_pool_cost,
            nonce=nonce,
            cost_models=cost_models,
            price_mem=price_mem,
            price_step=price_step,
            max_tx_ex_mem=max_tx_ex_mem,
            max_tx_ex_steps=max_tx_ex_steps,
            max_block_ex_mem=max_block_ex_mem,
            max_block_ex_steps=max_block_ex_steps,
            max_val_size=max_val_size,
            collateral_percent=collateral_percent,
            max_collateral_inputs=max_collateral_inputs,
            coins_per_utxo_size=coins_per_utxo_size,
            pvt_motion_no_confidence=pvt_motion_no_confidence,
            pvt_committee_normal=pvt_committee_normal,
            pvt_committee_no_confidence=pvt_committee_no_confidence,
            pvt_hard_fork_initiation=pvt_hard_fork_initiation,
            pvt_pp_security_group=pvt_pp_security_group,
            dvt_motion_no_confidence=dvt_motion_no_confidence,
            dvt_committee_normal=dvt_committee_normal,
            dvt_committee_no_confidence=dvt_committee_no_confidence,
            dvt_update_to_constitution=dvt_update_to_constitution,
            dvt_hard_fork_initiation=dvt_hard_fork_initiation,
            dvt_pp_network_group=dvt_pp_network_group,
            dvt_pp_economic_group=dvt_pp_economic_group,
            dvt_pp_technical_group=dvt_pp_technical_group,
            dvt_pp_gov_group=dvt_pp_gov_group,
            dvt_treasury_withdrawal=dvt_treasury_withdrawal,
            committee_min_size=committee_min_size,
            committee_max_term_length=committee_max_term_length,
            gov_action_lifetime=gov_action_lifetime,
            gov_action_deposit=gov_action_deposit,
            drep_deposit=drep_deposit,
            drep_activity=drep_activity,
            min_fee_ref_script_cost_per_byte=min_fee_ref_script_cost_per_byte,
            emax=emax,
            nopt=nopt,
            cost_models_raw=cost_models_raw,
        )

        protocol_params_dto.additional_properties = d
        return protocol_params_dto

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
