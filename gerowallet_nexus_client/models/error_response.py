from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ErrorResponse")


@_attrs_define
class ErrorResponse:
    """The body of an error response. Every field is optional.

    Attributes:
        error (str | Unset): A short error title.
        error_code (str | Unset): A fixed code, such as MISSING_API_KEY.
        message (str | Unset): What went wrong.
        status (int | Unset): The HTTP status code.
        retry_after (int | Unset): Seconds to wait before retrying.
        details (list[str] | Unset):
        timestamp (str | Unset):
    """

    error: str | Unset = UNSET
    error_code: str | Unset = UNSET
    message: str | Unset = UNSET
    status: int | Unset = UNSET
    retry_after: int | Unset = UNSET
    details: list[str] | Unset = UNSET
    timestamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        error_code = self.error_code

        message = self.message

        status = self.status

        retry_after = self.retry_after

        details: list[str] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details

        timestamp = self.timestamp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if message is not UNSET:
            field_dict["message"] = message
        if status is not UNSET:
            field_dict["status"] = status
        if retry_after is not UNSET:
            field_dict["retryAfter"] = retry_after
        if details is not UNSET:
            field_dict["details"] = details
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = d.pop("error", UNSET)

        error_code = d.pop("errorCode", UNSET)

        message = d.pop("message", UNSET)

        status = d.pop("status", UNSET)

        retry_after = d.pop("retryAfter", UNSET)

        details = cast(list[str], d.pop("details", UNSET))

        timestamp = d.pop("timestamp", UNSET)

        error_response = cls(
            error=error,
            error_code=error_code,
            message=message,
            status=status,
            retry_after=retry_after,
            details=details,
            timestamp=timestamp,
        )

        error_response.additional_properties = d
        return error_response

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
