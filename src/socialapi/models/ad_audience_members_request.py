from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_audience_member import AdAudienceMember


T = TypeVar("T", bound="AdAudienceMembersRequest")


@_attrs_define
class AdAudienceMembersRequest:
    """
    Attributes:
        members (list[AdAudienceMember]): 1 to 10000 members.
        hashed (bool | Unset): True when email, phone, first_name, last_name and external_id are already lowercase
            SHA-256 hex.
    """

    members: list[AdAudienceMember]
    hashed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        hashed = self.hashed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "members": members,
            }
        )
        if hashed is not UNSET:
            field_dict["hashed"] = hashed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_audience_member import AdAudienceMember  # noqa: PLC0415

        d = dict(src_dict)
        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = AdAudienceMember.from_dict(members_item_data)

            members.append(members_item)

        hashed = d.pop("hashed", UNSET)

        ad_audience_members_request = cls(
            members=members,
            hashed=hashed,
        )

        ad_audience_members_request.additional_properties = d
        return ad_audience_members_request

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
