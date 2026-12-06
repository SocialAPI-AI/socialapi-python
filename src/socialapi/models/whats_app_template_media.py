from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WhatsAppTemplateMedia")


@_attrs_define
class WhatsAppTemplateMedia:
    """
    Attributes:
        filename (str | Unset): Filename is the file name shown to the recipient. Documents only. Example: invoice.pdf.
        link (str | Unset): Link is a public HTTPS URL WhatsApp can download the file from. Example:
            https://example.com/header.jpg.
        media_id (str | Unset): MediaID is a media_id returned by POST /v1/media/upload. Example:
            550e8400-e29b-41d4-a716-446655440000.
    """

    filename: str | Unset = UNSET
    link: str | Unset = UNSET
    media_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        link = self.link

        media_id = self.media_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if filename is not UNSET:
            field_dict["filename"] = filename
        if link is not UNSET:
            field_dict["link"] = link
        if media_id is not UNSET:
            field_dict["media_id"] = media_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filename = d.pop("filename", UNSET)

        link = d.pop("link", UNSET)

        media_id = d.pop("media_id", UNSET)

        whats_app_template_media = cls(
            filename=filename,
            link=link,
            media_id=media_id,
        )

        whats_app_template_media.additional_properties = d
        return whats_app_template_media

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
