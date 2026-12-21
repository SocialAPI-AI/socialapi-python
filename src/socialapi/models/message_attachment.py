from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.message_attachment_type import MessageAttachmentType
from ..types import UNSET, Unset

T = TypeVar("T", bound="MessageAttachment")


@_attrs_define
class MessageAttachment:
    """
    Attributes:
        type_ (MessageAttachmentType):
        url (str): URL is the attachment's URL, empty when there is none to open.
        voice (bool): Voice is true for a recorded voice note.
        mime_type (str | Unset): MimeType is omitted when unknown. Example: image/jpeg.
        name (str | Unset): Name is the file name, or the title of shared content. Omitted when unknown.
        size (int | Unset): Size is in bytes. Omitted when unknown.
    """

    type_: MessageAttachmentType
    url: str
    voice: bool
    mime_type: str | Unset = UNSET
    name: str | Unset = UNSET
    size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        url = self.url

        voice = self.voice

        mime_type = self.mime_type

        name = self.name

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "url": url,
                "voice": voice,
            }
        )
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type
        if name is not UNSET:
            field_dict["name"] = name
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = MessageAttachmentType(d.pop("type"))

        url = d.pop("url")

        voice = d.pop("voice")

        mime_type = d.pop("mime_type", UNSET)

        name = d.pop("name", UNSET)

        size = d.pop("size", UNSET)

        message_attachment = cls(
            type_=type_,
            url=url,
            voice=voice,
            mime_type=mime_type,
            name=name,
            size=size,
        )

        message_attachment.additional_properties = d
        return message_attachment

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
