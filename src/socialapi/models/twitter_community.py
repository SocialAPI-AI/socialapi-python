from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TwitterCommunity")


@_attrs_define
class TwitterCommunity:
    """
    Attributes:
        id (str):  Example: 1501234567890123456.
        member_count (int):  Example: 321.
        name (str):  Example: Go developers.
        access (str | Unset): Who can read the Community, in X's words. Example: Public.
        created_at (datetime.datetime | Unset):  Example: 2026-01-02T03:04:05.000Z.
        description (str | Unset):  Example: Everything about Go.
        join_policy (str | Unset): Who can join it, in X's words. Example: Open.
    """

    id: str
    member_count: int
    name: str
    access: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    description: str | Unset = UNSET
    join_policy: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        member_count = self.member_count

        name = self.name

        access = self.access

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        description = self.description

        join_policy = self.join_policy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "member_count": member_count,
                "name": name,
            }
        )
        if access is not UNSET:
            field_dict["access"] = access
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if join_policy is not UNSET:
            field_dict["join_policy"] = join_policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        member_count = d.pop("member_count")

        name = d.pop("name")

        access = d.pop("access", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        description = d.pop("description", UNSET)

        join_policy = d.pop("join_policy", UNSET)

        twitter_community = cls(
            id=id,
            member_count=member_count,
            name=name,
            access=access,
            created_at=created_at,
            description=description,
            join_policy=join_policy,
        )

        twitter_community.additional_properties = d
        return twitter_community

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
