from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssignLocationRequest")


@_attrs_define
class AssignLocationRequest:
    """
    Attributes:
        brand_id (str):  Example: b7f9....
        manager_email (str | Unset): Email address of a person to invite as a manager of the location once it is
            assigned. The Google login must be an owner of the location. A refused invitation does not fail the assignment:
            read the result in manager_invite. Example: jane@agency.example.
    """

    brand_id: str
    manager_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        brand_id = self.brand_id

        manager_email = self.manager_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "brand_id": brand_id,
            }
        )
        if manager_email is not UNSET:
            field_dict["manager_email"] = manager_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brand_id = d.pop("brand_id")

        manager_email = d.pop("manager_email", UNSET)

        assign_location_request = cls(
            brand_id=brand_id,
            manager_email=manager_email,
        )

        assign_location_request.additional_properties = d
        return assign_location_request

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
