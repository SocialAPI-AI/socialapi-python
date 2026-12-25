from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.automation_sending_reason import AutomationSendingReason
from ..models.automation_sending_status import AutomationSendingStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationSending")


@_attrs_define
class AutomationSending:
    """
    Attributes:
        status (AutomationSendingStatus):
        reason (AutomationSendingReason | Unset):
        until (datetime.datetime | Unset): When the state named by reason ends. For messaging_restricted it is the date
            Meta named, or when sending is tried next if Meta named none, and it can move later. Omitted for volume and when
            status is normal Example: 2026-12-24T18:00:00Z.
    """

    status: AutomationSendingStatus
    reason: AutomationSendingReason | Unset = UNSET
    until: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        until: str | Unset = UNSET
        if not isinstance(self.until, Unset):
            until = self.until.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = AutomationSendingStatus(d.pop("status"))

        _reason = d.pop("reason", UNSET)
        reason: AutomationSendingReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = AutomationSendingReason(_reason)

        _until = d.pop("until", UNSET)
        until: datetime.datetime | Unset
        if isinstance(_until, Unset):
            until = UNSET
        else:
            until = datetime.datetime.fromisoformat(_until)

        automation_sending = cls(
            status=status,
            reason=reason,
            until=until,
        )

        automation_sending.additional_properties = d
        return automation_sending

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
