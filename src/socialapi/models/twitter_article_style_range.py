from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.twitter_article_style import TwitterArticleStyle

T = TypeVar("T", bound="TwitterArticleStyleRange")


@_attrs_define
class TwitterArticleStyleRange:
    """
    Attributes:
        length (int):  Example: 5.
        offset (int): Where the part starts, counted from 0. Example: 0.
        style (TwitterArticleStyle):
    """

    length: int
    offset: int
    style: TwitterArticleStyle
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        length = self.length

        offset = self.offset

        style = self.style.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "length": length,
                "offset": offset,
                "style": style,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        length = d.pop("length")

        offset = d.pop("offset")

        style = TwitterArticleStyle(d.pop("style"))

        twitter_article_style_range = cls(
            length=length,
            offset=offset,
            style=style,
        )

        twitter_article_style_range.additional_properties = d
        return twitter_article_style_range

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
