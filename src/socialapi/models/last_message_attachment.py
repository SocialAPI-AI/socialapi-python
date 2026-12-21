from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.message_attachment_type import MessageAttachmentType

T = TypeVar("T", bound="LastMessageAttachment")


@_attrs_define
class LastMessageAttachment:
    """
    Attributes:
        type_ (MessageAttachmentType):
        voice (bool): Voice is true for a recorded voice note.
    """

    type_: MessageAttachmentType
    voice: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        voice = self.voice

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "voice": voice,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = MessageAttachmentType(d.pop("type"))

        voice = d.pop("voice")

        last_message_attachment = cls(
            type_=type_,
            voice=voice,
        )

        last_message_attachment.additional_properties = d
        return last_message_attachment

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
