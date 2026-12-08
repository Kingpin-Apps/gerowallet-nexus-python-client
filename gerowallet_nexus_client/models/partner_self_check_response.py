from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        key (Key | Unset): Which key this is. Never the key itself, only its public prefix.
        origin (Origin | Unset): The request's Origin, and the key's registered origins.
        embed_mode (str | Unset): Which embed topology this request came from, derived from whether an Origin header was
            presented: browser-direct or server-proxied. Null on the dashboard, which is neither. Example: browser-direct.
        scope (Scope | Unset): The endpoint allowlist stored on the key.
        entitlements (Entitlements | Unset): Add-on grants carried by the key itself.
        fee (Fee | Unset): The partner fee configured on the key.
        route_policy (list[RoutePolicyRule] | Unset): Per-token venue restrictions, if any.
        problems (list[Problem] | Unset): Everything wrong with this key or this request. Empty means nothing is wrong,
            which is itself the answer.
    """

    key: Key | Unset = UNSET
    origin: Origin | Unset = UNSET
    embed_mode: str | Unset = UNSET
    scope: Scope | Unset = UNSET
    entitlements: Entitlements | Unset = UNSET
    fee: Fee | Unset = UNSET
    route_policy: list[RoutePolicyRule] | Unset = UNSET
    problems: list[Problem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.key, Unset):
            key = self.key.to_dict()

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        embed_mode = self.embed_mode

        scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.to_dict()

        entitlements: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entitlements, Unset):
            entitlements = self.entitlements.to_dict()

        fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee, Unset):
            fee = self.fee.to_dict()

        route_policy: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.route_policy, Unset):
            route_policy = []
            for route_policy_item_data in self.route_policy:
                route_policy_item = route_policy_item_data.to_dict()
                route_policy.append(route_policy_item)

        problems: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.problems, Unset):
            problems = []
            for problems_item_data in self.problems:
                problems_item = problems_item_data.to_dict()
                problems.append(problems_item)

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
        _key = d.pop("key", UNSET)
        key: Key | Unset
        if isinstance(_key, Unset):
            key = UNSET
        else:
            key = Key.from_dict(_key)

        _origin = d.pop("origin", UNSET)
        origin: Origin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = Origin.from_dict(_origin)

        embed_mode = d.pop("embedMode", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: Scope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = Scope.from_dict(_scope)

        _entitlements = d.pop("entitlements", UNSET)
        entitlements: Entitlements | Unset
        if isinstance(_entitlements, Unset):
            entitlements = UNSET
        else:
            entitlements = Entitlements.from_dict(_entitlements)

        _fee = d.pop("fee", UNSET)
        fee: Fee | Unset
        if isinstance(_fee, Unset):
            fee = UNSET
        else:
            fee = Fee.from_dict(_fee)

        _route_policy = d.pop("routePolicy", UNSET)
        route_policy: list[RoutePolicyRule] | Unset = UNSET
        if _route_policy is not UNSET:
            route_policy = []
            for route_policy_item_data in _route_policy:
                route_policy_item = RoutePolicyRule.from_dict(route_policy_item_data)

                route_policy.append(route_policy_item)

        _problems = d.pop("problems", UNSET)
        problems: list[Problem] | Unset = UNSET
        if _problems is not UNSET:
            problems = []
            for problems_item_data in _problems:
                problems_item = Problem.from_dict(problems_item_data)

                problems.append(problems_item)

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
