from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.twitter_post_count import TwitterPostCount


T = TypeVar("T", bound="TwitterPostCountsResponse")


@_attrs_define
class TwitterPostCountsResponse:
    """
    Attributes:
        data (list[TwitterPostCount]): One entry per minute, hour or day.
        total_post_count (int): The posts counted on this page. Example: 128.
        next_cursor (str | Unset): Send it as cursor for the next page. Missing on the last page.
    """

    data: list[TwitterPostCount]
    total_post_count: int
    next_cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        total_post_count = self.total_post_count

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "total_post_count": total_post_count,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.twitter_post_count import TwitterPostCount  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = TwitterPostCount.from_dict(data_item_data)

            data.append(data_item)

        total_post_count = d.pop("total_post_count")

        next_cursor = d.pop("next_cursor", UNSET)

        twitter_post_counts_response = cls(
            data=data,
            total_post_count=total_post_count,
            next_cursor=next_cursor,
        )

        twitter_post_counts_response.additional_properties = d
        return twitter_post_counts_response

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
