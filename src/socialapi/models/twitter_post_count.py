from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TwitterPostCount")


@_attrs_define
class TwitterPostCount:
    """
    Attributes:
        end (datetime.datetime):  Example: 2026-12-21T00:00:00.000Z.
        post_count (int):  Example: 128.
        start (datetime.datetime):  Example: 2026-12-20T00:00:00.000Z.
    """

    end: datetime.datetime
    post_count: int
    start: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end.isoformat()

        post_count = self.post_count

        start = self.start.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "end": end,
                "post_count": post_count,
                "start": start,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end = datetime.datetime.fromisoformat(d.pop("end"))

        post_count = d.pop("post_count")

        start = datetime.datetime.fromisoformat(d.pop("start"))

        twitter_post_count = cls(
            end=end,
            post_count=post_count,
            start=start,
        )

        twitter_post_count.additional_properties = d
        return twitter_post_count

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
