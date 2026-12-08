from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credential_transaction_dto import CredentialTransactionDto


T = TypeVar("T", bound="CredentialTransactionsDto")


@_attrs_define
class CredentialTransactionsDto:
    """Transactions touching one payment credential

    Attributes:
        credential (str | Unset): The payment credential exactly as it appeared in the request Example:
            87be75696aea59b41b36415d0b7c8b7a0c21fe3dd5a63939acfbc3a0.
        transactions (list[CredentialTransactionDto] | Unset): Distinct transactions touching any address under the
            credential, newest first, capped at the request's limit for this credential alone. Empty when the credential has
            no history in the window.
    """

    credential: str | Unset = UNSET
    transactions: list[CredentialTransactionDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

        transactions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.transactions, Unset):
            transactions = []
            for transactions_item_data in self.transactions:
                transactions_item = transactions_item_data.to_dict()
                transactions.append(transactions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credential is not UNSET:
            field_dict["credential"] = credential
        if transactions is not UNSET:
            field_dict["transactions"] = transactions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.credential_transaction_dto import CredentialTransactionDto

        d = dict(src_dict)
        credential = d.pop("credential", UNSET)

        _transactions = d.pop("transactions", UNSET)
        transactions: list[CredentialTransactionDto] | Unset = UNSET
        if _transactions is not UNSET:
            transactions = []
            for transactions_item_data in _transactions:
                transactions_item = CredentialTransactionDto.from_dict(transactions_item_data)

                transactions.append(transactions_item)

        credential_transactions_dto = cls(
            credential=credential,
            transactions=transactions,
        )

        credential_transactions_dto.additional_properties = d
        return credential_transactions_dto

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
