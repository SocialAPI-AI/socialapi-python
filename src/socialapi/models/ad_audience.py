from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_audience_type import AdAudienceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_audience_raw import AdAudienceRaw


T = TypeVar("T", bound="AdAudience")


@_attrs_define
class AdAudience:
    """
    Attributes:
        id (str):  Example: 23850000000000001.
        name (str):  Example: Newsletter subscribers.
        type_ (AdAudienceType):
        approximate_size (int | Unset): Approximate size the platform reports, when it reports one. Example: 12000.
        description (str | Unset):
        platform_status (str | Unset):
        raw (AdAudienceRaw | Unset):
        source_audience_id (str | Unset):
    """

    id: str
    name: str
    type_: AdAudienceType
    approximate_size: int | Unset = UNSET
    description: str | Unset = UNSET
    platform_status: str | Unset = UNSET
    raw: AdAudienceRaw | Unset = UNSET
    source_audience_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        type_ = self.type_.value

        approximate_size = self.approximate_size

        description = self.description

        platform_status = self.platform_status

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        source_audience_id = self.source_audience_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
            }
        )
        if approximate_size is not UNSET:
            field_dict["approximate_size"] = approximate_size
        if description is not UNSET:
            field_dict["description"] = description
        if platform_status is not UNSET:
            field_dict["platform_status"] = platform_status
        if raw is not UNSET:
            field_dict["raw"] = raw
        if source_audience_id is not UNSET:
            field_dict["source_audience_id"] = source_audience_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_audience_raw import AdAudienceRaw  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        type_ = AdAudienceType(d.pop("type"))

        approximate_size = d.pop("approximate_size", UNSET)

        description = d.pop("description", UNSET)

        platform_status = d.pop("platform_status", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdAudienceRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdAudienceRaw.from_dict(_raw)

        source_audience_id = d.pop("source_audience_id", UNSET)

        ad_audience = cls(
            id=id,
            name=name,
            type_=type_,
            approximate_size=approximate_size,
            description=description,
            platform_status=platform_status,
            raw=raw,
            source_audience_id=source_audience_id,
        )

        ad_audience.additional_properties = d
        return ad_audience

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
