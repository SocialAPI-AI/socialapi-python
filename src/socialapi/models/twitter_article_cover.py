from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TwitterArticleCover")


@_attrs_define
class TwitterArticleCover:
    """
    Attributes:
        media_id (str): The ID of the image at X. Example: 1880028106020515840.
        media_category (str | Unset): The category the image was uploaded with. Example: tweet_image.
    """

    media_id: str
    media_category: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media_id = self.media_id

        media_category = self.media_category

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "media_id": media_id,
            }
        )
        if media_category is not UNSET:
            field_dict["media_category"] = media_category

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        media_id = d.pop("media_id")

        media_category = d.pop("media_category", UNSET)

        twitter_article_cover = cls(
            media_id=media_id,
            media_category=media_category,
        )

        twitter_article_cover.additional_properties = d
        return twitter_article_cover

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
