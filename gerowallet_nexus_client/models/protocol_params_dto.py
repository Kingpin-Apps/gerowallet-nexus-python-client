from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.protocol_params_dto_cost_models import ProtocolParamsDtoCostModels
    from ..models.protocol_params_dto_cost_models_raw import ProtocolParamsDtoCostModelsRaw


T = TypeVar("T", bound="ProtocolParamsDto")


@_attrs_define
class ProtocolParamsDto:
    """
    Attributes:
        min_fee_a (int | Unset):
        min_fee_b (int | Unset):
        max_block_size (int | Unset):
        max_tx_size (int | Unset):
        max_block_header_size (int | Unset):
        key_deposit (str | Unset):
        pool_deposit (str | Unset):
        a0 (float | Unset):
        rho (float | Unset):
        tau (float | Unset):
        decentralisation_param (float | Unset):
        extra_entropy (str | Unset):
        protocol_major_ver (int | Unset):
        protocol_minor_ver (int | Unset):
        min_utxo (str | Unset):
        min_pool_cost (str | Unset):
        nonce (str | Unset):
        cost_models (ProtocolParamsDtoCostModels | Unset): Plutus cost models per language, keyed by position ("0", "1",
            ...) in ledger order. Prefer costModelsRaw, which carries the same values as ordered arrays and cannot be
            misread by a client that sorts the keys as text.
        price_mem (float | Unset):
        price_step (float | Unset):
        max_tx_ex_mem (str | Unset):
        max_tx_ex_steps (str | Unset):
        max_block_ex_mem (str | Unset):
        max_block_ex_steps (str | Unset):
        max_val_size (str | Unset):
        collateral_percent (float | Unset):
        max_collateral_inputs (int | Unset):
        coins_per_utxo_size (str | Unset):
        pvt_motion_no_confidence (float | Unset):
        pvt_committee_normal (float | Unset):
        pvt_committee_no_confidence (float | Unset):
        pvt_hard_fork_initiation (float | Unset):
        pvt_pp_security_group (float | Unset):
        dvt_motion_no_confidence (float | Unset):
        dvt_committee_normal (float | Unset):
        dvt_committee_no_confidence (float | Unset):
        dvt_update_to_constitution (float | Unset):
        dvt_hard_fork_initiation (float | Unset):
        dvt_pp_network_group (float | Unset):
        dvt_pp_economic_group (float | Unset):
        dvt_pp_technical_group (float | Unset):
        dvt_pp_gov_group (float | Unset):
        dvt_treasury_withdrawal (float | Unset):
        committee_min_size (int | Unset):
        committee_max_term_length (int | Unset):
        gov_action_lifetime (int | Unset):
        gov_action_deposit (int | Unset):
        drep_deposit (int | Unset):
        drep_activity (int | Unset):
        min_fee_ref_script_cost_per_byte (float | Unset):
        emax (int | Unset):
        nopt (int | Unset):
        cost_models_raw (ProtocolParamsDtoCostModelsRaw | Unset): Plutus cost models per language as ordered arrays —
            the form the node, Ogmios, Koios and transaction builders use. Pass these to any builder that computes a script
            integrity hash (Mesh's network parameter takes number[][]); letting a builder fall back to its own bundled cost
            models is a common cause of a transaction the node then rejects for a mismatched hash. Null when the upstream
            keys do not form a complete 0..n-1 index set, since an array in the wrong order would cause that same rejection
            rather than an obvious error.
    """

    min_fee_a: int | Unset = UNSET
    min_fee_b: int | Unset = UNSET
    max_block_size: int | Unset = UNSET
    max_tx_size: int | Unset = UNSET
    max_block_header_size: int | Unset = UNSET
    key_deposit: str | Unset = UNSET
    pool_deposit: str | Unset = UNSET
    a0: float | Unset = UNSET
    rho: float | Unset = UNSET
    tau: float | Unset = UNSET
    decentralisation_param: float | Unset = UNSET
    extra_entropy: str | Unset = UNSET
    protocol_major_ver: int | Unset = UNSET
    protocol_minor_ver: int | Unset = UNSET
    min_utxo: str | Unset = UNSET
    min_pool_cost: str | Unset = UNSET
    nonce: str | Unset = UNSET
    cost_models: ProtocolParamsDtoCostModels | Unset = UNSET
    price_mem: float | Unset = UNSET
    price_step: float | Unset = UNSET
    max_tx_ex_mem: str | Unset = UNSET
    max_tx_ex_steps: str | Unset = UNSET
    max_block_ex_mem: str | Unset = UNSET
    max_block_ex_steps: str | Unset = UNSET
    max_val_size: str | Unset = UNSET
    collateral_percent: float | Unset = UNSET
    max_collateral_inputs: int | Unset = UNSET
    coins_per_utxo_size: str | Unset = UNSET
    pvt_motion_no_confidence: float | Unset = UNSET
    pvt_committee_normal: float | Unset = UNSET
    pvt_committee_no_confidence: float | Unset = UNSET
    pvt_hard_fork_initiation: float | Unset = UNSET
    pvt_pp_security_group: float | Unset = UNSET
    dvt_motion_no_confidence: float | Unset = UNSET
    dvt_committee_normal: float | Unset = UNSET
    dvt_committee_no_confidence: float | Unset = UNSET
    dvt_update_to_constitution: float | Unset = UNSET
    dvt_hard_fork_initiation: float | Unset = UNSET
    dvt_pp_network_group: float | Unset = UNSET
    dvt_pp_economic_group: float | Unset = UNSET
    dvt_pp_technical_group: float | Unset = UNSET
    dvt_pp_gov_group: float | Unset = UNSET
    dvt_treasury_withdrawal: float | Unset = UNSET
    committee_min_size: int | Unset = UNSET
    committee_max_term_length: int | Unset = UNSET
    gov_action_lifetime: int | Unset = UNSET
    gov_action_deposit: int | Unset = UNSET
    drep_deposit: int | Unset = UNSET
    drep_activity: int | Unset = UNSET
    min_fee_ref_script_cost_per_byte: float | Unset = UNSET
    emax: int | Unset = UNSET
    nopt: int | Unset = UNSET
    cost_models_raw: ProtocolParamsDtoCostModelsRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        min_fee_a = self.min_fee_a

        min_fee_b = self.min_fee_b

        max_block_size = self.max_block_size

        max_tx_size = self.max_tx_size

        max_block_header_size = self.max_block_header_size

        key_deposit = self.key_deposit

        pool_deposit = self.pool_deposit

        a0 = self.a0

        rho = self.rho

        tau = self.tau

        decentralisation_param = self.decentralisation_param

        extra_entropy = self.extra_entropy

        protocol_major_ver = self.protocol_major_ver

        protocol_minor_ver = self.protocol_minor_ver

        min_utxo = self.min_utxo

        min_pool_cost = self.min_pool_cost

        nonce = self.nonce

        cost_models: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost_models, Unset):
            cost_models = self.cost_models.to_dict()

        price_mem = self.price_mem

        price_step = self.price_step

        max_tx_ex_mem = self.max_tx_ex_mem

        max_tx_ex_steps = self.max_tx_ex_steps

        max_block_ex_mem = self.max_block_ex_mem

        max_block_ex_steps = self.max_block_ex_steps

        max_val_size = self.max_val_size

        collateral_percent = self.collateral_percent

        max_collateral_inputs = self.max_collateral_inputs

        coins_per_utxo_size = self.coins_per_utxo_size

        pvt_motion_no_confidence = self.pvt_motion_no_confidence

        pvt_committee_normal = self.pvt_committee_normal

        pvt_committee_no_confidence = self.pvt_committee_no_confidence

        pvt_hard_fork_initiation = self.pvt_hard_fork_initiation

        pvt_pp_security_group = self.pvt_pp_security_group

        dvt_motion_no_confidence = self.dvt_motion_no_confidence

        dvt_committee_normal = self.dvt_committee_normal

        dvt_committee_no_confidence = self.dvt_committee_no_confidence

        dvt_update_to_constitution = self.dvt_update_to_constitution

        dvt_hard_fork_initiation = self.dvt_hard_fork_initiation

        dvt_pp_network_group = self.dvt_pp_network_group

        dvt_pp_economic_group = self.dvt_pp_economic_group

        dvt_pp_technical_group = self.dvt_pp_technical_group

        dvt_pp_gov_group = self.dvt_pp_gov_group

        dvt_treasury_withdrawal = self.dvt_treasury_withdrawal

        committee_min_size = self.committee_min_size

        committee_max_term_length = self.committee_max_term_length

        gov_action_lifetime = self.gov_action_lifetime

        gov_action_deposit = self.gov_action_deposit

        drep_deposit = self.drep_deposit

        drep_activity = self.drep_activity

        min_fee_ref_script_cost_per_byte = self.min_fee_ref_script_cost_per_byte

        emax = self.emax

        nopt = self.nopt

        cost_models_raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost_models_raw, Unset):
            cost_models_raw = self.cost_models_raw.to_dict()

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
        from ..models.protocol_params_dto_cost_models import ProtocolParamsDtoCostModels
        from ..models.protocol_params_dto_cost_models_raw import ProtocolParamsDtoCostModelsRaw

        d = dict(src_dict)
        min_fee_a = d.pop("minFeeA", UNSET)

        min_fee_b = d.pop("minFeeB", UNSET)

        max_block_size = d.pop("maxBlockSize", UNSET)

        max_tx_size = d.pop("maxTxSize", UNSET)

        max_block_header_size = d.pop("maxBlockHeaderSize", UNSET)

        key_deposit = d.pop("keyDeposit", UNSET)

        pool_deposit = d.pop("poolDeposit", UNSET)

        a0 = d.pop("a0", UNSET)

        rho = d.pop("rho", UNSET)

        tau = d.pop("tau", UNSET)

        decentralisation_param = d.pop("decentralisationParam", UNSET)

        extra_entropy = d.pop("extraEntropy", UNSET)

        protocol_major_ver = d.pop("protocolMajorVer", UNSET)

        protocol_minor_ver = d.pop("protocolMinorVer", UNSET)

        min_utxo = d.pop("minUtxo", UNSET)

        min_pool_cost = d.pop("minPoolCost", UNSET)

        nonce = d.pop("nonce", UNSET)

        _cost_models = d.pop("costModels", UNSET)
        cost_models: ProtocolParamsDtoCostModels | Unset
        if isinstance(_cost_models, Unset):
            cost_models = UNSET
        else:
            cost_models = ProtocolParamsDtoCostModels.from_dict(_cost_models)

        price_mem = d.pop("priceMem", UNSET)

        price_step = d.pop("priceStep", UNSET)

        max_tx_ex_mem = d.pop("maxTxExMem", UNSET)

        max_tx_ex_steps = d.pop("maxTxExSteps", UNSET)

        max_block_ex_mem = d.pop("maxBlockExMem", UNSET)

        max_block_ex_steps = d.pop("maxBlockExSteps", UNSET)

        max_val_size = d.pop("maxValSize", UNSET)

        collateral_percent = d.pop("collateralPercent", UNSET)

        max_collateral_inputs = d.pop("maxCollateralInputs", UNSET)

        coins_per_utxo_size = d.pop("coinsPerUtxoSize", UNSET)

        pvt_motion_no_confidence = d.pop("pvtMotionNoConfidence", UNSET)

        pvt_committee_normal = d.pop("pvtCommitteeNormal", UNSET)

        pvt_committee_no_confidence = d.pop("pvtCommitteeNoConfidence", UNSET)

        pvt_hard_fork_initiation = d.pop("pvtHardForkInitiation", UNSET)

        pvt_pp_security_group = d.pop("pvtPPSecurityGroup", UNSET)

        dvt_motion_no_confidence = d.pop("dvtMotionNoConfidence", UNSET)

        dvt_committee_normal = d.pop("dvtCommitteeNormal", UNSET)

        dvt_committee_no_confidence = d.pop("dvtCommitteeNoConfidence", UNSET)

        dvt_update_to_constitution = d.pop("dvtUpdateToConstitution", UNSET)

        dvt_hard_fork_initiation = d.pop("dvtHardForkInitiation", UNSET)

        dvt_pp_network_group = d.pop("dvtPPNetworkGroup", UNSET)

        dvt_pp_economic_group = d.pop("dvtPPEconomicGroup", UNSET)

        dvt_pp_technical_group = d.pop("dvtPPTechnicalGroup", UNSET)

        dvt_pp_gov_group = d.pop("dvtPPGovGroup", UNSET)

        dvt_treasury_withdrawal = d.pop("dvtTreasuryWithdrawal", UNSET)

        committee_min_size = d.pop("committeeMinSize", UNSET)

        committee_max_term_length = d.pop("committeeMaxTermLength", UNSET)

        gov_action_lifetime = d.pop("govActionLifetime", UNSET)

        gov_action_deposit = d.pop("govActionDeposit", UNSET)

        drep_deposit = d.pop("drepDeposit", UNSET)

        drep_activity = d.pop("drepActivity", UNSET)

        min_fee_ref_script_cost_per_byte = d.pop("minFeeRefScriptCostPerByte", UNSET)

        emax = d.pop("emax", UNSET)

        nopt = d.pop("nopt", UNSET)

        _cost_models_raw = d.pop("costModelsRaw", UNSET)
        cost_models_raw: ProtocolParamsDtoCostModelsRaw | Unset
        if isinstance(_cost_models_raw, Unset):
            cost_models_raw = UNSET
        else:
            cost_models_raw = ProtocolParamsDtoCostModelsRaw.from_dict(_cost_models_raw)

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
