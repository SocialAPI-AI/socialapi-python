from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..models.whats_app_onboarding import WhatsAppOnboarding
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connect_request_metadata import ConnectRequestMetadata


T = TypeVar("T", bound="ConnectRequest")


@_attrs_define
class ConnectRequest:
    """
    Attributes:
        platform (Platform):
        brand_id (str | Unset): BrandID optionally specifies which brand to attach the account to. If omitted, a new
            brand is auto-created. Example: b_01HZ9X3Q4R5M6N7P8V2K0W1J.
        extra_permissions (list[str] | Unset): ExtraPermissions are X permissions to request on top of permissions.
            Platform twitter only. They are requested only when you name them here, and a reconnect keeps the ones the
            account already holds. Valid values: bookmarks, lists, mutes, followers, likes, spaces. Example: ['bookmarks',
            'lists'].
        manager_email (str | Unset): Email address of a person to invite as a manager of the Google Business Profile
            once it is connected. Platform google only. The Google login that connects must be an owner of the profile. A
            refused invitation does not fail the connection: read the result in manager_invite. Example:
            jane@agency.example.
        metadata (ConnectRequestMetadata | Unset): Metadata contains platform-specific connection data. For tiktok,
            connection_type "creator" connects through TikTok's Content Posting API instead of the default Business API
            ("business"). For linkedin, connection_type "profile" or "organization" limits the connect to the member profile
            or to company Pages; without it, one authorization offers both, and the user picks one when there are several.
        onboarding (WhatsAppOnboarding | Unset):
        permissions (list[str] | Unset): Permissions are the permissions to request for this account. If omitted, the
            brand's existing selection for this platform applies, and a brand with none gets every permission. Valid values:
            posts.read, posts.write, comments.read, comments.write, messages.read, messages.write, reviews.read,
            reviews.write, analytics.read. Example: ['comments.read', 'comments.write'].
        redirect_uri (str | Unset): RedirectURI is the customer's URL to redirect the user to after OAuth completes.
            If you have registered redirect URIs in the dashboard, the value must match one of them.
            If you have none registered, any valid https URI is accepted. If omitted, the default HTML success page is
            shown. Example: https://app.acme.com/oauth/done.
        select_account (bool | Unset): Set to true to have the platform ask the person which account to connect, instead
            of continuing with the account already signed in on their browser. Applied on platforms that offer an account
            choice at login. The other platforms accept the field and show their usual login screen. Example: True.
        state (str | Unset): CustomerState is an opaque value echoed back to the customer's redirect URI. Max 512 chars.
            Example: session_abc123.
    """

    platform: Platform
    brand_id: str | Unset = UNSET
    extra_permissions: list[str] | Unset = UNSET
    manager_email: str | Unset = UNSET
    metadata: ConnectRequestMetadata | Unset = UNSET
    onboarding: WhatsAppOnboarding | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    redirect_uri: str | Unset = UNSET
    select_account: bool | Unset = UNSET
    state: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        brand_id = self.brand_id

        extra_permissions: list[str] | Unset = UNSET
        if not isinstance(self.extra_permissions, Unset):
            extra_permissions = self.extra_permissions

        manager_email = self.manager_email

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        onboarding: str | Unset = UNSET
        if not isinstance(self.onboarding, Unset):
            onboarding = self.onboarding.value

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        redirect_uri = self.redirect_uri

        select_account = self.select_account

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
            }
        )
        if brand_id is not UNSET:
            field_dict["brand_id"] = brand_id
        if extra_permissions is not UNSET:
            field_dict["extra_permissions"] = extra_permissions
        if manager_email is not UNSET:
            field_dict["manager_email"] = manager_email
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if onboarding is not UNSET:
            field_dict["onboarding"] = onboarding
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if redirect_uri is not UNSET:
            field_dict["redirect_uri"] = redirect_uri
        if select_account is not UNSET:
            field_dict["select_account"] = select_account
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connect_request_metadata import ConnectRequestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        platform = Platform(d.pop("platform"))

        brand_id = d.pop("brand_id", UNSET)

        extra_permissions = cast(list[str], d.pop("extra_permissions", UNSET))

        manager_email = d.pop("manager_email", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: ConnectRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = ConnectRequestMetadata.from_dict(_metadata)

        _onboarding = d.pop("onboarding", UNSET)
        onboarding: WhatsAppOnboarding | Unset
        if isinstance(_onboarding, Unset):
            onboarding = UNSET
        else:
            onboarding = WhatsAppOnboarding(_onboarding)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        redirect_uri = d.pop("redirect_uri", UNSET)

        select_account = d.pop("select_account", UNSET)

        state = d.pop("state", UNSET)

        connect_request = cls(
            platform=platform,
            brand_id=brand_id,
            extra_permissions=extra_permissions,
            manager_email=manager_email,
            metadata=metadata,
            onboarding=onboarding,
            permissions=permissions,
            redirect_uri=redirect_uri,
            select_account=select_account,
            state=state,
        )

        connect_request.additional_properties = d
        return connect_request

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
