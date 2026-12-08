from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.entitlements import Entitlements
    from ..models.fee import Fee
    from ..models.key import Key
    from ..models.origin import Origin
    from ..models.problem import Problem
    from ..models.route_policy_rule import RoutePolicyRule
    from ..models.scope import Scope


T = TypeVar("T", bound="PartnerSelfCheckResponse")


@_attrs_define
class PartnerSelfCheckResponse:
    """Diagnosis of a partner key: its configuration, and every reason a request with it would be refused.

    Attributes:
        key (Key | None | Unset): Identity of the key the diagnosis is about.
        origin (None | Origin | Unset): The Origin this request presented, and how it relates to the key.
        embed_mode (None | str | Unset): Which embed topology this request came from, derived from whether an Origin
            header was presented: browser-direct or server-proxied. Null on the dashboard, which is neither. Example:
            browser-direct.
        scope (None | Scope | Unset): The endpoint allowlist stamped on the key.
        entitlements (Entitlements | None | Unset): Add-on grants carried by the key itself.
        fee (Fee | None | Unset): The partner fee configuration on the key.
        route_policy (list[RoutePolicyRule] | None | Unset): Per-token venue restrictions, if any.
        problems (list[Problem] | None | Unset): Everything wrong with this key or this request. Empty means nothing is
            wrong, which is itself the answer.
    """

    key: Key | None | Unset = UNSET
    origin: None | Origin | Unset = UNSET
    embed_mode: None | str | Unset = UNSET
    scope: None | Scope | Unset = UNSET
    entitlements: Entitlements | None | Unset = UNSET
    fee: Fee | None | Unset = UNSET
    route_policy: list[RoutePolicyRule] | None | Unset = UNSET
    problems: list[Problem] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.entitlements import Entitlements
        from ..models.fee import Fee
        from ..models.key import Key
        from ..models.origin import Origin
        from ..models.scope import Scope

        key: dict[str, Any] | None | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        elif isinstance(self.key, Key):
            key = self.key.to_dict()
        else:
            key = self.key

        origin: dict[str, Any] | None | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        elif isinstance(self.origin, Origin):
            origin = self.origin.to_dict()
        else:
            origin = self.origin

        embed_mode: None | str | Unset
        if isinstance(self.embed_mode, Unset):
            embed_mode = UNSET
        else:
            embed_mode = self.embed_mode

        scope: dict[str, Any] | None | Unset
        if isinstance(self.scope, Unset):
            scope = UNSET
        elif isinstance(self.scope, Scope):
            scope = self.scope.to_dict()
        else:
            scope = self.scope

        entitlements: dict[str, Any] | None | Unset
        if isinstance(self.entitlements, Unset):
            entitlements = UNSET
        elif isinstance(self.entitlements, Entitlements):
            entitlements = self.entitlements.to_dict()
        else:
            entitlements = self.entitlements

        fee: dict[str, Any] | None | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        elif isinstance(self.fee, Fee):
            fee = self.fee.to_dict()
        else:
            fee = self.fee

        route_policy: list[dict[str, Any]] | None | Unset
        if isinstance(self.route_policy, Unset):
            route_policy = UNSET
        elif isinstance(self.route_policy, list):
            route_policy = []
            for route_policy_type_0_item_data in self.route_policy:
                route_policy_type_0_item = route_policy_type_0_item_data.to_dict()
                route_policy.append(route_policy_type_0_item)

        else:
            route_policy = self.route_policy

        problems: list[dict[str, Any]] | None | Unset
        if isinstance(self.problems, Unset):
            problems = UNSET
        elif isinstance(self.problems, list):
            problems = []
            for problems_type_0_item_data in self.problems:
                problems_type_0_item = problems_type_0_item_data.to_dict()
                problems.append(problems_type_0_item)

        else:
            problems = self.problems

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if origin is not UNSET:
            field_dict["origin"] = origin
        if embed_mode is not UNSET:
            field_dict["embedMode"] = embed_mode
        if scope is not UNSET:
            field_dict["scope"] = scope
        if entitlements is not UNSET:
            field_dict["entitlements"] = entitlements
        if fee is not UNSET:
            field_dict["fee"] = fee
        if route_policy is not UNSET:
            field_dict["routePolicy"] = route_policy
        if problems is not UNSET:
            field_dict["problems"] = problems

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entitlements import Entitlements
        from ..models.fee import Fee
        from ..models.key import Key
        from ..models.origin import Origin
        from ..models.problem import Problem
        from ..models.route_policy_rule import RoutePolicyRule
        from ..models.scope import Scope

        d = dict(src_dict)

        def _parse_key(data: object) -> Key | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                key_type_0 = Key.from_dict(data)

                return key_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Key | None | Unset, data)

        key = _parse_key(d.pop("key", UNSET))

        def _parse_origin(data: object) -> None | Origin | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                origin_type_0 = Origin.from_dict(data)

                return origin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Origin | Unset, data)

        origin = _parse_origin(d.pop("origin", UNSET))

        def _parse_embed_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embed_mode = _parse_embed_mode(d.pop("embedMode", UNSET))

        def _parse_scope(data: object) -> None | Scope | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scope_type_0 = Scope.from_dict(data)

                return scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Scope | Unset, data)

        scope = _parse_scope(d.pop("scope", UNSET))

        def _parse_entitlements(data: object) -> Entitlements | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                entitlements_type_0 = Entitlements.from_dict(data)

                return entitlements_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Entitlements | None | Unset, data)

        entitlements = _parse_entitlements(d.pop("entitlements", UNSET))

        def _parse_fee(data: object) -> Fee | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fee_type_0 = Fee.from_dict(data)

                return fee_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Fee | None | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_route_policy(data: object) -> list[RoutePolicyRule] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                route_policy_type_0 = []
                _route_policy_type_0 = data
                for route_policy_type_0_item_data in _route_policy_type_0:
                    route_policy_type_0_item = RoutePolicyRule.from_dict(route_policy_type_0_item_data)

                    route_policy_type_0.append(route_policy_type_0_item)

                return route_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RoutePolicyRule] | None | Unset, data)

        route_policy = _parse_route_policy(d.pop("routePolicy", UNSET))

        def _parse_problems(data: object) -> list[Problem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                problems_type_0 = []
                _problems_type_0 = data
                for problems_type_0_item_data in _problems_type_0:
                    problems_type_0_item = Problem.from_dict(problems_type_0_item_data)

                    problems_type_0.append(problems_type_0_item)

                return problems_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Problem] | None | Unset, data)

        problems = _parse_problems(d.pop("problems", UNSET))

        partner_self_check_response = cls(
            key=key,
            origin=origin,
            embed_mode=embed_mode,
            scope=scope,
            entitlements=entitlements,
            fee=fee,
            route_policy=route_policy,
            problems=problems,
        )

        partner_self_check_response.additional_properties = d
        return partner_self_check_response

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
