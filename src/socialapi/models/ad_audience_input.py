from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_audience_type import AdAudienceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_audience_input_options import AdAudienceInputOptions


T = TypeVar("T", bound="AdAudienceInput")


@_attrs_define
class AdAudienceInput:
    """
    Attributes:
        description (str | Unset):
        name (str | Unset):  Example: Newsletter subscribers.
        options (AdAudienceInputOptions | Unset):
        source_audience_id (str | Unset):
        type_ (AdAudienceType | Unset):
    """

    description: str | Unset = UNSET
    name: str | Unset = UNSET
    options: AdAudienceInputOptions | Unset = UNSET
    source_audience_id: str | Unset = UNSET
    type_: AdAudienceType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        name = self.name

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        source_audience_id = self.source_audience_id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name
        if options is not UNSET:
            field_dict["options"] = options
        if source_audience_id is not UNSET:
            field_dict["source_audience_id"] = source_audience_id
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_audience_input_options import AdAudienceInputOptions  # noqa: PLC0415

        d = dict(src_dict)
        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        _options = d.pop("options", UNSET)
        options: AdAudienceInputOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = AdAudienceInputOptions.from_dict(_options)

        source_audience_id = d.pop("source_audience_id", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: AdAudienceType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AdAudienceType(_type_)

        ad_audience_input = cls(
            description=description,
            name=name,
            options=options,
            source_audience_id=source_audience_id,
            type_=type_,
        )

        ad_audience_input.additional_properties = d
        return ad_audience_input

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
