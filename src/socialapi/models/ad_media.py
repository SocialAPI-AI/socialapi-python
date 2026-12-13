from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_media_type import AdMediaType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_media_raw import AdMediaRaw


T = TypeVar("T", bound="AdMedia")


@_attrs_define
class AdMedia:
    """
    Attributes:
        id (str):  Example: 9a1b2c3d4e5f.
        type_ (AdMediaType):
        raw (AdMediaRaw | Unset):
        url (str | Unset):  Example: https://example.com/media.jpg.
    """

    id: str
    type_: AdMediaType
    raw: AdMediaRaw | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
            }
        )
        if raw is not UNSET:
            field_dict["raw"] = raw
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_media_raw import AdMediaRaw  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = AdMediaType(d.pop("type"))

        _raw = d.pop("raw", UNSET)
        raw: AdMediaRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdMediaRaw.from_dict(_raw)

        url = d.pop("url", UNSET)

        ad_media = cls(
            id=id,
            type_=type_,
            raw=raw,
            url=url,
        )

        ad_media.additional_properties = d
        return ad_media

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
