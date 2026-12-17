from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.google_manager_role import GoogleManagerRole

T = TypeVar("T", bound="GoogleManager")


@_attrs_define
class GoogleManager:
    """
    Attributes:
        id (str):  Example: 103847562910384756291.
        name (str): The invited email address while the invitation is pending, then the
            person's name once they accept it. Example: jane@agency.example.
        pending (bool): True until the person accepts the invitation. Example: True.
        role (GoogleManagerRole):
    """

    id: str
    name: str
    pending: bool
    role: GoogleManagerRole
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        pending = self.pending

        role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "pending": pending,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        pending = d.pop("pending")

        role = GoogleManagerRole(d.pop("role"))

        google_manager = cls(
            id=id,
            name=name,
            pending=pending,
            role=role,
        )

        google_manager.additional_properties = d
        return google_manager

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
