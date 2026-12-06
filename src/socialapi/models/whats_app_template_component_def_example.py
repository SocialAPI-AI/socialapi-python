from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WhatsAppTemplateComponentDefExample")


@_attrs_define
class WhatsAppTemplateComponentDefExample:
    """Example carries WhatsApp's sample values. For a TEXT BODY/HEADER it is
    {"body_text":[["v1","v2"]]} / {"header_text":["v1"]}. For an IMAGE, VIDEO or
    DOCUMENT HEADER it is {"header_handle":["<value>"]}, where the value is a
    public HTTPS URL, a media_id from POST /v1/media/upload, or a WhatsApp
    upload handle. Required for approval when the component contains variables
    and for every media HEADER.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        whats_app_template_component_def_example = cls()

        whats_app_template_component_def_example.additional_properties = d
        return whats_app_template_component_def_example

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
