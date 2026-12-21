from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInviteRequest")


@_attrs_define
class CreateInviteRequest:
    """
    Attributes:
        brand_id (str):  Example: b_01HZ9X3Q4R5M6N7P8V2K0W1J.
        expires_in_days (int):  Example: 7.
        platform (Platform):
        manager_email (str | Unset): Email address of a person to invite as a manager of the Google Business Profile the
            invite connects. Platform google only. The person who opens the invite link first sees a page that names this
            manager, and can choose not to add them unless manager_only is true. The Google login that connects must be an
            owner of the profile. A refused invitation does not fail the connection, but with manager_only it connects
            nothing. Read the result in manager_invite. Example: jane@agency.example.
        manager_only (bool | Unset): Set to true to connect the profile through the Google login of manager_email
            instead of the login of the person who opens the link. That person only signs in to add manager_email as a
            manager. The profile is connected to the brand, and account.connected is sent, once manager_email has access to
            it. Requires manager_email to be the email of a Google login you already connected to SocialAPI.ai, otherwise
            the request fails with validation.manager_login_required. Follow the result in manager_invite of GET
            /v1/invites. Example: False.
        permissions (list[str] | Unset): The permissions the connected account gets, which are the only ones the invited
            person is asked to grant. Omit it to keep the brand's current permissions for this platform, or to give every
            permission if it has none. Valid values: posts.read, posts.write, comments.read, comments.write, messages.read,
            messages.write, reviews.read, reviews.write, analytics.read. Example: ['comments.read', 'comments.write'].
        select_account (bool | Unset): Set to true to have the platform ask the person which account to connect, instead
            of continuing with the account already signed in on their browser. Applied on platforms that offer an account
            choice at login. The other platforms accept the field and show their usual login screen. The invite link applies
            it to the login it opens. Example: True.
    """

    brand_id: str
    expires_in_days: int
    platform: Platform
    manager_email: str | Unset = UNSET
    manager_only: bool | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    select_account: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        brand_id = self.brand_id

        expires_in_days = self.expires_in_days

        platform = self.platform.value

        manager_email = self.manager_email

        manager_only = self.manager_only

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        select_account = self.select_account

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "brand_id": brand_id,
                "expires_in_days": expires_in_days,
                "platform": platform,
            }
        )
        if manager_email is not UNSET:
            field_dict["manager_email"] = manager_email
        if manager_only is not UNSET:
            field_dict["manager_only"] = manager_only
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if select_account is not UNSET:
            field_dict["select_account"] = select_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brand_id = d.pop("brand_id")

        expires_in_days = d.pop("expires_in_days")

        platform = Platform(d.pop("platform"))

        manager_email = d.pop("manager_email", UNSET)

        manager_only = d.pop("manager_only", UNSET)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        select_account = d.pop("select_account", UNSET)

        create_invite_request = cls(
            brand_id=brand_id,
            expires_in_days=expires_in_days,
            platform=platform,
            manager_email=manager_email,
            manager_only=manager_only,
            permissions=permissions,
            select_account=select_account,
        )

        create_invite_request.additional_properties = d
        return create_invite_request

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
