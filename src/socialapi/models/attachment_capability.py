from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.send_attachment_type import SendAttachmentType

T = TypeVar("T", bound="AttachmentCapability")


@_attrs_define
class AttachmentCapability:
    """
    Attributes:
        max_bytes (int):  Example: 8388608.
        mime_types (list[str]): MimeTypes lists the accepted MIME types. An entry can be a wildcard, such as video/* or
            */*. Example: ['image/jpeg', 'image/png'].
        type_ (SendAttachmentType):
    """

    max_bytes: int
    mime_types: list[str]
    type_: SendAttachmentType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_bytes = self.max_bytes

        mime_types = self.mime_types

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "max_bytes": max_bytes,
                "mime_types": mime_types,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_bytes = d.pop("max_bytes")

        mime_types = cast(list[str], d.pop("mime_types"))

        type_ = SendAttachmentType(d.pop("type"))

        attachment_capability = cls(
            max_bytes=max_bytes,
            mime_types=mime_types,
            type_=type_,
        )

        attachment_capability.additional_properties = d
        return attachment_capability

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
