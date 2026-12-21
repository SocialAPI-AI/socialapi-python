from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SavedReply")


@_attrs_define
class SavedReply:
    """
    Attributes:
        created_at (datetime.datetime): When the saved reply was created.
        id (str): Saved reply ID. Example: 3f0c9a52-6d1e-4f7b-9a53-0c2f1f6f7e11.
        text (str): The reply itself. Line breaks are kept. Example: We are open Monday to Friday, 9:00 to 18:00..
        title (str): Name shown in the list. Example: Opening hours.
        updated_at (datetime.datetime): When the saved reply was last changed.
    """

    created_at: datetime.datetime
    id: str
    text: str
    title: str
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = self.id

        text = self.text

        title = self.title

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "text": text,
                "title": title,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id")

        text = d.pop("text")

        title = d.pop("title")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        saved_reply = cls(
            created_at=created_at,
            id=id,
            text=text,
            title=title,
            updated_at=updated_at,
        )

        saved_reply.additional_properties = d
        return saved_reply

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
