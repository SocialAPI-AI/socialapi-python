from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reaction_actor import ReactionActor

T = TypeVar("T", bound="MessageReaction")


@_attrs_define
class MessageReaction:
    """
    Attributes:
        actor (ReactionActor):
        created_at (datetime.datetime):
        emoji (str):  Example: ❤️.
    """

    actor: ReactionActor
    created_at: datetime.datetime
    emoji: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        actor = self.actor.value

        created_at = self.created_at.isoformat()

        emoji = self.emoji

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actor": actor,
                "created_at": created_at,
                "emoji": emoji,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        actor = ReactionActor(d.pop("actor"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        emoji = d.pop("emoji")

        message_reaction = cls(
            actor=actor,
            created_at=created_at,
            emoji=emoji,
        )

        message_reaction.additional_properties = d
        return message_reaction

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
