from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VideoCoverConstraints")


@_attrs_define
class VideoCoverConstraints:
    """
    Attributes:
        frame (bool): Frame is true when `video_cover_timestamp_ms` (a frame of the video) is sent to the platform.
        image (bool): Image is true when `cover_url` (a cover image) is sent to the platform.
    """

    frame: bool
    image: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        frame = self.frame

        image = self.image

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "frame": frame,
                "image": image,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        frame = d.pop("frame")

        image = d.pop("image")

        video_cover_constraints = cls(
            frame=frame,
            image=image,
        )

        video_cover_constraints.additional_properties = d
        return video_cover_constraints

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
