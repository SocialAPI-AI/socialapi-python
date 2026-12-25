from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TwitterNewsStory")


@_attrs_define
class TwitterNewsStory:
    """
    Attributes:
        id (str):  Example: 1989418137272422538.
        post_ids (list[str]): The posts the story is about. Example: ['1989409257394245835'].
        title (str):  Example: City opens its first tram line.
        category (str | Unset):  Example: News.
        disclaimer (str | Unset): X's notice about how the story was written. Show it with the story. Example: This
            story is a summary of posts on X and may evolve over time..
        hook (str | Unset): One sentence that introduces the story. Example: The tram is back after 60 years..
        summary (str | Unset):  Example: The first tram left at 6 this morning..
        updated_at (datetime.datetime | Unset):  Example: 2026-12-17T16:21:41.000Z.
    """

    id: str
    post_ids: list[str]
    title: str
    category: str | Unset = UNSET
    disclaimer: str | Unset = UNSET
    hook: str | Unset = UNSET
    summary: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        post_ids = self.post_ids

        title = self.title

        category = self.category

        disclaimer = self.disclaimer

        hook = self.hook

        summary = self.summary

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "post_ids": post_ids,
                "title": title,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category
        if disclaimer is not UNSET:
            field_dict["disclaimer"] = disclaimer
        if hook is not UNSET:
            field_dict["hook"] = hook
        if summary is not UNSET:
            field_dict["summary"] = summary
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        post_ids = cast(list[str], d.pop("post_ids"))

        title = d.pop("title")

        category = d.pop("category", UNSET)

        disclaimer = d.pop("disclaimer", UNSET)

        hook = d.pop("hook", UNSET)

        summary = d.pop("summary", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        twitter_news_story = cls(
            id=id,
            post_ids=post_ids,
            title=title,
            category=category,
            disclaimer=disclaimer,
            hook=hook,
            summary=summary,
            updated_at=updated_at,
        )

        twitter_news_story.additional_properties = d
        return twitter_news_story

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
