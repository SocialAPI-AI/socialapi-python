from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.twitter_article_content import TwitterArticleContent
    from ..models.twitter_article_cover import TwitterArticleCover


T = TypeVar("T", bound="TwitterArticleDraft")


@_attrs_define
class TwitterArticleDraft:
    """
    Attributes:
        content_state (TwitterArticleContent):
        title (str): The title of the Article. Example: What changed in our July release.
        cover_media (TwitterArticleCover | Unset):
    """

    content_state: TwitterArticleContent
    title: str
    cover_media: TwitterArticleCover | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content_state = self.content_state.to_dict()

        title = self.title

        cover_media: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cover_media, Unset):
            cover_media = self.cover_media.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "content_state": content_state,
                "title": title,
            }
        )
        if cover_media is not UNSET:
            field_dict["cover_media"] = cover_media

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.twitter_article_content import TwitterArticleContent  # noqa: PLC0415
        from ..models.twitter_article_cover import TwitterArticleCover  # noqa: PLC0415

        d = dict(src_dict)
        content_state = TwitterArticleContent.from_dict(d.pop("content_state"))

        title = d.pop("title")

        _cover_media = d.pop("cover_media", UNSET)
        cover_media: TwitterArticleCover | Unset
        if isinstance(_cover_media, Unset):
            cover_media = UNSET
        else:
            cover_media = TwitterArticleCover.from_dict(_cover_media)

        twitter_article_draft = cls(
            content_state=content_state,
            title=title,
            cover_media=cover_media,
        )

        twitter_article_draft.additional_properties = d
        return twitter_article_draft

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
