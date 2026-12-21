from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CommentCapabilities")


@_attrs_define
class CommentCapabilities:
    """
    Attributes:
        can_delete (bool):  Example: True.
        can_hide (bool):  Example: True.
        can_like (bool):  Example: True.
        can_private_reply (bool):  Example: True.
        can_reply (bool):  Example: True.
        can_reply_with_media (bool): CanReplyWithMedia is true when a reply to this comment can carry an image. Example:
            True.
    """

    can_delete: bool
    can_hide: bool
    can_like: bool
    can_private_reply: bool
    can_reply: bool
    can_reply_with_media: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_delete = self.can_delete

        can_hide = self.can_hide

        can_like = self.can_like

        can_private_reply = self.can_private_reply

        can_reply = self.can_reply

        can_reply_with_media = self.can_reply_with_media

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_delete": can_delete,
                "can_hide": can_hide,
                "can_like": can_like,
                "can_private_reply": can_private_reply,
                "can_reply": can_reply,
                "can_reply_with_media": can_reply_with_media,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_delete = d.pop("can_delete")

        can_hide = d.pop("can_hide")

        can_like = d.pop("can_like")

        can_private_reply = d.pop("can_private_reply")

        can_reply = d.pop("can_reply")

        can_reply_with_media = d.pop("can_reply_with_media")

        comment_capabilities = cls(
            can_delete=can_delete,
            can_hide=can_hide,
            can_like=can_like,
            can_private_reply=can_private_reply,
            can_reply=can_reply,
            can_reply_with_media=can_reply_with_media,
        )

        comment_capabilities.additional_properties = d
        return comment_capabilities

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
