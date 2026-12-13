from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_conversion_event import AdConversionEvent


T = TypeVar("T", bound="AdConversionBatch")


@_attrs_define
class AdConversionBatch:
    """
    Attributes:
        destination_id (str):  Example: 1234567890.
        events (list[AdConversionEvent]):
        hashed (bool | Unset): True when every identifier in user_data is already SHA-256 hex.
    """

    destination_id: str
    events: list[AdConversionEvent]
    hashed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        destination_id = self.destination_id

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        hashed = self.hashed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "destination_id": destination_id,
                "events": events,
            }
        )
        if hashed is not UNSET:
            field_dict["hashed"] = hashed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_conversion_event import AdConversionEvent  # noqa: PLC0415

        d = dict(src_dict)
        destination_id = d.pop("destination_id")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = AdConversionEvent.from_dict(events_item_data)

            events.append(events_item)

        hashed = d.pop("hashed", UNSET)

        ad_conversion_batch = cls(
            destination_id=destination_id,
            events=events,
            hashed=hashed,
        )

        ad_conversion_batch.additional_properties = d
        return ad_conversion_batch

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
