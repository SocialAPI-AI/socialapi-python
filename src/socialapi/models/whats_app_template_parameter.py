from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.whats_app_template_parameter_type import WhatsAppTemplateParameterType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.whats_app_template_media import WhatsAppTemplateMedia


T = TypeVar("T", bound="WhatsAppTemplateParameter")


@_attrs_define
class WhatsAppTemplateParameter:
    """
    Attributes:
        type_ (WhatsAppTemplateParameterType):
        document (WhatsAppTemplateMedia | Unset):
        image (WhatsAppTemplateMedia | Unset):
        text (str | Unset): Text is the substituted value when Type is "text". Example: John.
        video (WhatsAppTemplateMedia | Unset):
    """

    type_: WhatsAppTemplateParameterType
    document: WhatsAppTemplateMedia | Unset = UNSET
    image: WhatsAppTemplateMedia | Unset = UNSET
    text: str | Unset = UNSET
    video: WhatsAppTemplateMedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.image, Unset):
            image = self.image.to_dict()

        text = self.text

        video: dict[str, Any] | Unset = UNSET
        if not isinstance(self.video, Unset):
            video = self.video.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if document is not UNSET:
            field_dict["document"] = document
        if image is not UNSET:
            field_dict["image"] = image
        if text is not UNSET:
            field_dict["text"] = text
        if video is not UNSET:
            field_dict["video"] = video

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.whats_app_template_media import WhatsAppTemplateMedia  # noqa: PLC0415

        d = dict(src_dict)
        type_ = WhatsAppTemplateParameterType(d.pop("type"))

        _document = d.pop("document", UNSET)
        document: WhatsAppTemplateMedia | Unset
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = WhatsAppTemplateMedia.from_dict(_document)

        _image = d.pop("image", UNSET)
        image: WhatsAppTemplateMedia | Unset
        if isinstance(_image, Unset):
            image = UNSET
        else:
            image = WhatsAppTemplateMedia.from_dict(_image)

        text = d.pop("text", UNSET)

        _video = d.pop("video", UNSET)
        video: WhatsAppTemplateMedia | Unset
        if isinstance(_video, Unset):
            video = UNSET
        else:
            video = WhatsAppTemplateMedia.from_dict(_video)

        whats_app_template_parameter = cls(
            type_=type_,
            document=document,
            image=image,
            text=text,
            video=video,
        )

        whats_app_template_parameter.additional_properties = d
        return whats_app_template_parameter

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
