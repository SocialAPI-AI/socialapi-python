from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_targeting_type import AdTargetingType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_targeting_option_raw import AdTargetingOptionRaw


T = TypeVar("T", bound="AdTargetingOption")


@_attrs_define
class AdTargetingOption:
    """
    Attributes:
        id (str):  Example: 6003139266461.
        name (str):  Example: Running.
        type_ (AdTargetingType):
        path (list[str] | Unset): Category path, broadest first.
        raw (AdTargetingOptionRaw | Unset):
    """

    id: str
    name: str
    type_: AdTargetingType
    path: list[str] | Unset = UNSET
    raw: AdTargetingOptionRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        type_ = self.type_.value

        path: list[str] | Unset = UNSET
        if not isinstance(self.path, Unset):
            path = self.path

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
            }
        )
        if path is not UNSET:
            field_dict["path"] = path
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_targeting_option_raw import AdTargetingOptionRaw  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        type_ = AdTargetingType(d.pop("type"))

        path = cast(list[str], d.pop("path", UNSET))

        _raw = d.pop("raw", UNSET)
        raw: AdTargetingOptionRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdTargetingOptionRaw.from_dict(_raw)

        ad_targeting_option = cls(
            id=id,
            name=name,
            type_=type_,
            path=path,
            raw=raw,
        )

        ad_targeting_option.additional_properties = d
        return ad_targeting_option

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
