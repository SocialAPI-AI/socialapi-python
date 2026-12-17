from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.manager_invite import ManagerInvite


T = TypeVar("T", bound="InviteListItem")


@_attrs_define
class InviteListItem:
    """
    Attributes:
        created_at (datetime.datetime):  Example: 2026-03-27T12:00:00Z.
        expires_at (datetime.datetime):  Example: 2026-04-03T12:00:00Z.
        id (str):  Example: inv_01HZ9X3Q4R5M6N7P8V2K0W1J.
        is_active (bool):  Example: True.
        manager_only (bool): Whether the person who opens the link only adds manager_email to their profile, which is
            then connected through that manager's Google login. Example: False.
        permissions (list[str] | None): The permissions chosen when the invite was created. null means the brand's
            current permissions for this platform apply when the invite is used, or every permission if it has none.
            Example: ['comments.read', 'comments.write'].
        platform (Platform):
        select_account (bool): Whether the login the invite link opens asks the person which account to connect, as
            chosen when the invite was created. Example: True.
        token (str):  Example: a55755cf....
        url (str):  Example: https://api.social-api.ai/invite/a55755cf....
        manager_email (str | Unset): The person to invite as a manager of the Google Business Profile the invite
            connects. Absent when none was named. Example: jane@agency.example.
        manager_invite (ManagerInvite | Unset):
    """

    created_at: datetime.datetime
    expires_at: datetime.datetime
    id: str
    is_active: bool
    manager_only: bool
    permissions: list[str] | None
    platform: Platform
    select_account: bool
    token: str
    url: str
    manager_email: str | Unset = UNSET
    manager_invite: ManagerInvite | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        id = self.id

        is_active = self.is_active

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

        manager_invite: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manager_invite, Unset):
            manager_invite = self.manager_invite.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "expires_at": expires_at,
                "id": id,
                "is_active": is_active,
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
        if manager_invite is not UNSET:
            field_dict["manager_invite"] = manager_invite

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.manager_invite import ManagerInvite  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = d.pop("id")

        is_active = d.pop("is_active")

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

        _manager_invite = d.pop("manager_invite", UNSET)
        manager_invite: ManagerInvite | Unset
        if isinstance(_manager_invite, Unset):
            manager_invite = UNSET
        else:
            manager_invite = ManagerInvite.from_dict(_manager_invite)

        invite_list_item = cls(
            created_at=created_at,
            expires_at=expires_at,
            id=id,
            is_active=is_active,
            manager_only=manager_only,
            permissions=permissions,
            platform=platform,
            select_account=select_account,
            token=token,
            url=url,
            manager_email=manager_email,
            manager_invite=manager_invite,
        )

        invite_list_item.additional_properties = d
        return invite_list_item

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
