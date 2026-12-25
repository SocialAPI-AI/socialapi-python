from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateAccountPermissionsRequest")


@_attrs_define
class UpdateAccountPermissionsRequest:
    """
    Attributes:
        permissions (list[str] | None | Unset): Permissions replaces the account's permissions. Required unless
            post_series_enabled or realtime_events_enabled is sent. Send null to give the account every permission,
            including ones added later. An empty list is rejected. Removing a permission immediately deletes the comments,
            messages, analytics and posts not published through SocialAPI.ai that it covers; posts published through
            SocialAPI.ai are kept. Valid values: posts.read, posts.write, comments.read, comments.write, messages.read,
            messages.write, reviews.read, reviews.write, analytics.read. Example: ['comments.read', 'comments.write'].
        post_series_enabled (bool | Unset): PostSeriesEnabled turns daily post analytics history on or off for an X
            account. Off by default. X bills these post reads to your own X app. X accounts only. Example: True.
        realtime_events_enabled (bool | Unset): RealtimeEventsEnabled turns real-time events on or off for an X account.
            Off by default. X bills your own X app $0.005 per reply, mention, quote or repost and $0.010 per direct message
            received. Turning it on needs the Bearer Token of that app saved in your X credentials. X accounts only.
            Example: True.
    """

    permissions: list[str] | None | Unset = UNSET
    post_series_enabled: bool | Unset = UNSET
    realtime_events_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        permissions: list[str] | None | Unset
        if isinstance(self.permissions, Unset):
            permissions = UNSET
        elif isinstance(self.permissions, list):
            permissions = self.permissions

        else:
            permissions = self.permissions

        post_series_enabled = self.post_series_enabled

        realtime_events_enabled = self.realtime_events_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if post_series_enabled is not UNSET:
            field_dict["post_series_enabled"] = post_series_enabled
        if realtime_events_enabled is not UNSET:
            field_dict["realtime_events_enabled"] = realtime_events_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_permissions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = cast(list[str], data)

                return permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        permissions = _parse_permissions(d.pop("permissions", UNSET))

        post_series_enabled = d.pop("post_series_enabled", UNSET)

        realtime_events_enabled = d.pop("realtime_events_enabled", UNSET)

        update_account_permissions_request = cls(
            permissions=permissions,
            post_series_enabled=post_series_enabled,
            realtime_events_enabled=realtime_events_enabled,
        )

        update_account_permissions_request.additional_properties = d
        return update_account_permissions_request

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
