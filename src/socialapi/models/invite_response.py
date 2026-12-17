from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..types import UNSET, Unset

T = TypeVar("T", bound="InviteResponse")


@_attrs_define
class InviteResponse:
    """
    Attributes:
        expires_at (datetime.datetime):  Example: 2026-04-03T12:00:00Z.
        id (str):  Example: inv_01HZ9X3Q4R5M6N7P8V2K0W1J.
        manager_only (bool): Whether the person who opens the link only adds manager_email to their profile, which is
            then connected through that manager's Google login. Example: False.
        permissions (list[str] | None): The permissions chosen when the invite was created. null means the brand's
            current permissions for this platform apply when the invite is used, or every permission if it has none.
            Example: ['comments.read', 'comments.write'].
        platform (Platform):
        select_account (bool): Whether the login the invite link opens asks the person which account to connect, as
            chosen when the invite was created. Example: True.
        token (str):  Example: a55755cf75f73b56deb3dfe0c993fd36fc4c2bfa7.
        url (str):  Example: https://api.social-api.ai/invite/a55755cf....
        manager_email (str | Unset): The person to invite as a manager of the Google Business Profile the invite
            connects. Absent when none was named. Example: jane@agency.example.
    """

    expires_at: datetime.datetime
    id: str
    manager_only: bool
    permissions: list[str] | None
    platform: Platform
    select_account: bool
    token: str
    url: str
    manager_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at.isoformat()

        id = self.id

        manager_only = self.manager_only

        permissions: list[str] | None
        if isinstance(self.permissions, list):
            permissions = self.permissions

        else:
            permissions = self.permissions

        platform = self.platform.value

        select_account = self.select_account

        token = self.token

        url = self.url

        manager_email = self.manager_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires_at": expires_at,
                "id": id,
                "manager_only": manager_only,
                "permissions": permissions,
                "platform": platform,
                "select_account": select_account,
                "token": token,
                "url": url,
            }
        )
        if manager_email is not UNSET:
            field_dict["manager_email"] = manager_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = d.pop("id")

        manager_only = d.pop("manager_only")

        def _parse_permissions(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = cast(list[str], data)

                return permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        permissions = _parse_permissions(d.pop("permissions"))

        platform = Platform(d.pop("platform"))

        select_account = d.pop("select_account")

        token = d.pop("token")

        url = d.pop("url")

        manager_email = d.pop("manager_email", UNSET)

        invite_response = cls(
            expires_at=expires_at,
            id=id,
            manager_only=manager_only,
            permissions=permissions,
            platform=platform,
            select_account=select_account,
            token=token,
            url=url,
            manager_email=manager_email,
        )

        invite_response.additional_properties = d
        return invite_response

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
