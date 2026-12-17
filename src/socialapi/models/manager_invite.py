from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.manager_invite_status import ManagerInviteStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ManagerInvite")


@_attrs_define
class ManagerInvite:
    """
    Attributes:
        email (str):  Example: jane@agency.example.
        status (ManagerInviteStatus):
        updated_at (datetime.datetime):  Example: 2026-12-16T10:00:00Z.
        error_message (str | Unset): Why the invitation was refused or failed, in Google's own words when it
            gave a reason.
    """

    email: str
    status: ManagerInviteStatus
    updated_at: datetime.datetime
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        status = self.status.value

        updated_at = self.updated_at.isoformat()

        error_message = self.error_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "status": status,
                "updated_at": updated_at,
            }
        )
        if error_message is not UNSET:
            field_dict["error_message"] = error_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        status = ManagerInviteStatus(d.pop("status"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        error_message = d.pop("error_message", UNSET)

        manager_invite = cls(
            email=email,
            status=status,
            updated_at=updated_at,
            error_message=error_message,
        )

        manager_invite.additional_properties = d
        return manager_invite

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
