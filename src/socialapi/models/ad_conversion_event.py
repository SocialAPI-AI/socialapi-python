from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_conversion_custom_data import AdConversionCustomData
    from ..models.ad_conversion_event_options import AdConversionEventOptions
    from ..models.ad_conversion_user_data import AdConversionUserData


T = TypeVar("T", bound="AdConversionEvent")


@_attrs_define
class AdConversionEvent:
    """
    Attributes:
        event_name (str):  Example: Purchase.
        event_time (datetime.datetime):
        user_data (AdConversionUserData):
        action_source (str | Unset):  Example: website.
        custom_data (AdConversionCustomData | Unset):
        event_id (str | Unset): Deduplication id shared with the browser event, when there is one.
        options (AdConversionEventOptions | Unset):
    """

    event_name: str
    event_time: datetime.datetime
    user_data: AdConversionUserData
    action_source: str | Unset = UNSET
    custom_data: AdConversionCustomData | Unset = UNSET
    event_id: str | Unset = UNSET
    options: AdConversionEventOptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_name = self.event_name

        event_time = self.event_time.isoformat()

        user_data = self.user_data.to_dict()

        action_source = self.action_source

        custom_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_data, Unset):
            custom_data = self.custom_data.to_dict()

        event_id = self.event_id

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_name": event_name,
                "event_time": event_time,
                "user_data": user_data,
            }
        )
        if action_source is not UNSET:
            field_dict["action_source"] = action_source
        if custom_data is not UNSET:
            field_dict["custom_data"] = custom_data
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_conversion_custom_data import AdConversionCustomData  # noqa: PLC0415
        from ..models.ad_conversion_event_options import AdConversionEventOptions  # noqa: PLC0415
        from ..models.ad_conversion_user_data import AdConversionUserData  # noqa: PLC0415

        d = dict(src_dict)
        event_name = d.pop("event_name")

        event_time = datetime.datetime.fromisoformat(d.pop("event_time"))

        user_data = AdConversionUserData.from_dict(d.pop("user_data"))

        action_source = d.pop("action_source", UNSET)

        _custom_data = d.pop("custom_data", UNSET)
        custom_data: AdConversionCustomData | Unset
        if isinstance(_custom_data, Unset):
            custom_data = UNSET
        else:
            custom_data = AdConversionCustomData.from_dict(_custom_data)

        event_id = d.pop("event_id", UNSET)

        _options = d.pop("options", UNSET)
        options: AdConversionEventOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = AdConversionEventOptions.from_dict(_options)

        ad_conversion_event = cls(
            event_name=event_name,
            event_time=event_time,
            user_data=user_data,
            action_source=action_source,
            custom_data=custom_data,
            event_id=event_id,
            options=options,
        )

        ad_conversion_event.additional_properties = d
        return ad_conversion_event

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
