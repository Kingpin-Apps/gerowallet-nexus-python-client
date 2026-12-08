from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Problem")


@_attrs_define
class Problem:
    """One named thing that is wrong, what it means, and how to fix it.

    Attributes:
        code (str | Unset): A fixed, documented code. The whole set is listed on PartnerSelfCheckService.PROBLEM_CODES.
            Example: ORIGIN_NOT_REGISTERED.
        severity (str | Unset): error, warning or info. Example: error.
        message (str | Unset): What is wrong, stated about the caller's own system.
        fix (str | Unset): The action that fixes it.
    """

    code: str | Unset = UNSET
    severity: str | Unset = UNSET
    message: str | Unset = UNSET
    fix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        severity = self.severity

        message = self.message

        fix = self.fix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if severity is not UNSET:
            field_dict["severity"] = severity
        if message is not UNSET:
            field_dict["message"] = message
        if fix is not UNSET:
            field_dict["fix"] = fix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        severity = d.pop("severity", UNSET)

        message = d.pop("message", UNSET)

        fix = d.pop("fix", UNSET)

        problem = cls(
            code=code,
            severity=severity,
            message=message,
            fix=fix,
        )

        problem.additional_properties = d
        return problem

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
