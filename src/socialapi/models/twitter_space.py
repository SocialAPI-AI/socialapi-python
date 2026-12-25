from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author import Author


T = TypeVar("T", bound="TwitterSpace")


@_attrs_define
class TwitterSpace:
    """
    Attributes:
        creator (Author):
        id (str):  Example: 1DXxyRYNejbKM.
        is_ticketed (bool):  Example: False.
        participant_count (int):  Example: 240.
        state (str): live or scheduled. Example: live.
        subscriber_count (int):  Example: 35.
        title (str):  Example: Launch party.
        created_at (datetime.datetime | Unset):  Example: 2026-12-20T09:00:00.000Z.
        ended_at (datetime.datetime | Unset):  Example: 2026-12-24T19:00:00.000Z.
        lang (str | Unset): Language code of the Space. Absent when X sends none. Example: en.
        scheduled_start (datetime.datetime | Unset):  Example: 2026-12-24T18:00:00.000Z.
        started_at (datetime.datetime | Unset):  Example: 2026-12-24T18:01:00.000Z.
        updated_at (datetime.datetime | Unset):  Example: 2026-12-24T18:01:00.000Z.
    """

    creator: Author
    id: str
    is_ticketed: bool
    participant_count: int
    state: str
    subscriber_count: int
    title: str
    created_at: datetime.datetime | Unset = UNSET
    ended_at: datetime.datetime | Unset = UNSET
    lang: str | Unset = UNSET
    scheduled_start: datetime.datetime | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        creator = self.creator.to_dict()

        id = self.id

        is_ticketed = self.is_ticketed

        participant_count = self.participant_count

        state = self.state

        subscriber_count = self.subscriber_count

        title = self.title

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        ended_at: str | Unset = UNSET
        if not isinstance(self.ended_at, Unset):
            ended_at = self.ended_at.isoformat()

        lang = self.lang

        scheduled_start: str | Unset = UNSET
        if not isinstance(self.scheduled_start, Unset):
            scheduled_start = self.scheduled_start.isoformat()

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "creator": creator,
                "id": id,
                "is_ticketed": is_ticketed,
                "participant_count": participant_count,
                "state": state,
                "subscriber_count": subscriber_count,
                "title": title,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if lang is not UNSET:
            field_dict["lang"] = lang
        if scheduled_start is not UNSET:
            field_dict["scheduled_start"] = scheduled_start
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author import Author  # noqa: PLC0415

        d = dict(src_dict)
        creator = Author.from_dict(d.pop("creator"))

        id = d.pop("id")

        is_ticketed = d.pop("is_ticketed")

        participant_count = d.pop("participant_count")

        state = d.pop("state")

        subscriber_count = d.pop("subscriber_count")

        title = d.pop("title")

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _ended_at = d.pop("ended_at", UNSET)
        ended_at: datetime.datetime | Unset
        if isinstance(_ended_at, Unset):
            ended_at = UNSET
        else:
            ended_at = datetime.datetime.fromisoformat(_ended_at)

        lang = d.pop("lang", UNSET)

        _scheduled_start = d.pop("scheduled_start", UNSET)
        scheduled_start: datetime.datetime | Unset
        if isinstance(_scheduled_start, Unset):
            scheduled_start = UNSET
        else:
            scheduled_start = datetime.datetime.fromisoformat(_scheduled_start)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        twitter_space = cls(
            creator=creator,
            id=id,
            is_ticketed=is_ticketed,
            participant_count=participant_count,
            state=state,
            subscriber_count=subscriber_count,
            title=title,
            created_at=created_at,
            ended_at=ended_at,
            lang=lang,
            scheduled_start=scheduled_start,
            started_at=started_at,
            updated_at=updated_at,
        )

        twitter_space.additional_properties = d
        return twitter_space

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
