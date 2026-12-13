from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_audience_members_result_raw import AdAudienceMembersResultRaw


T = TypeVar("T", bound="AdAudienceMembersResult")


@_attrs_define
class AdAudienceMembersResult:
    """
    Attributes:
        received (int):  Example: 250.
        raw (AdAudienceMembersResultRaw | Unset):
    """

    received: int
    raw: AdAudienceMembersResultRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        received = self.received

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "received": received,
            }
        )
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_audience_members_result_raw import AdAudienceMembersResultRaw  # noqa: PLC0415

        d = dict(src_dict)
        received = d.pop("received")

        _raw = d.pop("raw", UNSET)
        raw: AdAudienceMembersResultRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdAudienceMembersResultRaw.from_dict(_raw)

        ad_audience_members_result = cls(
            received=received,
            raw=raw,
        )

        ad_audience_members_result.additional_properties = d
        return ad_audience_members_result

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
