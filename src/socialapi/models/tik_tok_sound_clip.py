from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokSoundClip")


@_attrs_define
class TikTokSoundClip:
    """
    Attributes:
        duration_ms (int): The clip length in milliseconds. Example: 30000.
        preview_url (str): Plays the clip. The link does not expire. Example: https://example.com/preview.mp3.
        sound_id (str): The value to send as platform_data.tiktok.music_sound_id when publishing. Example:
            7316010000000000101.
    """

    duration_ms: int
    preview_url: str
    sound_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        duration_ms = self.duration_ms

        preview_url = self.preview_url

        sound_id = self.sound_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "duration_ms": duration_ms,
                "preview_url": preview_url,
                "sound_id": sound_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        duration_ms = d.pop("duration_ms")

        preview_url = d.pop("preview_url")

        sound_id = d.pop("sound_id")

        tik_tok_sound_clip = cls(
            duration_ms=duration_ms,
            preview_url=preview_url,
            sound_id=sound_id,
        )

        tik_tok_sound_clip.additional_properties = d
        return tik_tok_sound_clip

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
