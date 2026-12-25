from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TwitterPublishedArticle")


@_attrs_define
class TwitterPublishedArticle:
    """
    Attributes:
        permalink (str):  Example: https://x.com/i/status/1899900000000000002.
        post_id (str):  Example: 1899900000000000002.
    """

    permalink: str
    post_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        permalink = self.permalink

        post_id = self.post_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "permalink": permalink,
                "post_id": post_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        permalink = d.pop("permalink")

        post_id = d.pop("post_id")

        twitter_published_article = cls(
            permalink=permalink,
            post_id=post_id,
        )

        twitter_published_article.additional_properties = d
        return twitter_published_article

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
