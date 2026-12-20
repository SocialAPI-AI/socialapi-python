from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_asset_type import AdAssetType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_asset_raw import AdAssetRaw


T = TypeVar("T", bound="AdAsset")


@_attrs_define
class AdAsset:
    """
    Attributes:
        id (str): The value the other ads routes take, for example as options.page_id, options.identity_id or
            destination_id. Example: 102938475610293.
        name (str):  Example: Acme Running.
        type_ (AdAssetType):
        parent_id (str | Unset): The Facebook Page an Instagram account is connected to. Example: 102938475610293.
        raw (AdAssetRaw | Unset):
        subtype (str | Unset): The identity_type of a TikTok identity, for example TT_USER. Example: TT_USER.
    """

    id: str
    name: str
    type_: AdAssetType
    parent_id: str | Unset = UNSET
    raw: AdAssetRaw | Unset = UNSET
    subtype: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        type_ = self.type_.value

        parent_id = self.parent_id

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        subtype = self.subtype

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
            }
        )
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if raw is not UNSET:
            field_dict["raw"] = raw
        if subtype is not UNSET:
            field_dict["subtype"] = subtype

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_asset_raw import AdAssetRaw  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        type_ = AdAssetType(d.pop("type"))

        parent_id = d.pop("parent_id", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdAssetRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdAssetRaw.from_dict(_raw)

        subtype = d.pop("subtype", UNSET)

        ad_asset = cls(
            id=id,
            name=name,
            type_=type_,
            parent_id=parent_id,
            raw=raw,
            subtype=subtype,
        )

        ad_asset.additional_properties = d
        return ad_asset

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
