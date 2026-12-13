from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_creative_input import AdCreativeInput
    from ..models.ad_input_options import AdInputOptions


T = TypeVar("T", bound="AdInput")


@_attrs_define
class AdInput:
    """
    Attributes:
        ad_set_id (str | Unset):  Example: 120210000000000002.
        creative (AdCreativeInput | Unset):
        creative_id (str | Unset):  Example: 120210000000000004.
        name (str | Unset):  Example: Carousel A.
        options (AdInputOptions | Unset):
        status (AdStatus | Unset):
    """

    ad_set_id: str | Unset = UNSET
    creative: AdCreativeInput | Unset = UNSET
    creative_id: str | Unset = UNSET
    name: str | Unset = UNSET
    options: AdInputOptions | Unset = UNSET
    status: AdStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ad_set_id = self.ad_set_id

        creative: dict[str, Any] | Unset = UNSET
        if not isinstance(self.creative, Unset):
            creative = self.creative.to_dict()

        creative_id = self.creative_id

        name = self.name

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ad_set_id is not UNSET:
            field_dict["ad_set_id"] = ad_set_id
        if creative is not UNSET:
            field_dict["creative"] = creative
        if creative_id is not UNSET:
            field_dict["creative_id"] = creative_id
        if name is not UNSET:
            field_dict["name"] = name
        if options is not UNSET:
            field_dict["options"] = options
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_creative_input import AdCreativeInput  # noqa: PLC0415
        from ..models.ad_input_options import AdInputOptions  # noqa: PLC0415

        d = dict(src_dict)
        ad_set_id = d.pop("ad_set_id", UNSET)

        _creative = d.pop("creative", UNSET)
        creative: AdCreativeInput | Unset
        if isinstance(_creative, Unset):
            creative = UNSET
        else:
            creative = AdCreativeInput.from_dict(_creative)

        creative_id = d.pop("creative_id", UNSET)

        name = d.pop("name", UNSET)

        _options = d.pop("options", UNSET)
        options: AdInputOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = AdInputOptions.from_dict(_options)

        _status = d.pop("status", UNSET)
        status: AdStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AdStatus(_status)

        ad_input = cls(
            ad_set_id=ad_set_id,
            creative=creative,
            creative_id=creative_id,
            name=name,
            options=options,
            status=status,
        )

        ad_input.additional_properties = d
        return ad_input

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
