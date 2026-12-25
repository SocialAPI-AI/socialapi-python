from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author import Author


T = TypeVar("T", bound="TwitterList")


@_attrs_define
class TwitterList:
    """
    Attributes:
        description (str):  Example: Reporters who cover our launches.
        follower_count (int):  Example: 12.
        id (str):  Example: 1845123456789012345.
        member_count (int):  Example: 48.
        name (str):  Example: Tech reporters.
        owner (Author):
        private (bool): True when only the owner can see the List. Example: False.
        created_at (datetime.datetime | Unset):  Example: 2026-12-01T09:00:00.000Z.
    """

    description: str
    follower_count: int
    id: str
    member_count: int
    name: str
    owner: Author
    private: bool
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        follower_count = self.follower_count

        id = self.id

        member_count = self.member_count

        name = self.name

        owner = self.owner.to_dict()

        private = self.private

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "follower_count": follower_count,
                "id": id,
                "member_count": member_count,
                "name": name,
                "owner": owner,
                "private": private,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author import Author  # noqa: PLC0415

        d = dict(src_dict)
        description = d.pop("description")

        follower_count = d.pop("follower_count")

        id = d.pop("id")

        member_count = d.pop("member_count")

        name = d.pop("name")

        owner = Author.from_dict(d.pop("owner"))

        private = d.pop("private")

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        twitter_list = cls(
            description=description,
            follower_count=follower_count,
            id=id,
            member_count=member_count,
            name=name,
            owner=owner,
            private=private,
            created_at=created_at,
        )

        twitter_list.additional_properties = d
        return twitter_list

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
