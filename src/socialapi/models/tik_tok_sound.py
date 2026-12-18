from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_sound_clip import TikTokSoundClip


T = TypeVar("T", bound="TikTokSound")


@_attrs_define
class TikTokSound:
    """
    Attributes:
        artist (str):  Example: Artist name.
        duration_ms (int): The track length in milliseconds. TikTok reports 0 for some tracks that are only part of a
            longer piece. Example: 182000.
        full_clip (None | TikTokSoundClip): The full-length clip, or null when TikTok offers none.
        genres (list[str]):  Example: ['POP'].
        music_id (str): Identifies the track. It is not the value a post sends: use a clip's sound_id. Example:
            7316010000000000001.
        name (str):  Example: Track name.
        preview_url (str): Plays the track. The link does not expire. Example: https://example.com/preview.mp3.
        rank (int): The track's position in the chosen country, 1 for the most popular. Example: 1.
        thumbnail_url (str):  Example: https://example.com/thumb.jpg.
        trending_clip (None | TikTokSoundClip): The most popular part of the track over the last 30 days, or null when
            TikTok offers none.
    """

    artist: str
    duration_ms: int
    full_clip: None | TikTokSoundClip
    genres: list[str]
    music_id: str
    name: str
    preview_url: str
    rank: int
    thumbnail_url: str
    trending_clip: None | TikTokSoundClip
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tik_tok_sound_clip import TikTokSoundClip  # noqa: PLC0415

        artist = self.artist

        duration_ms = self.duration_ms

        full_clip: dict[str, Any] | None
        if isinstance(self.full_clip, TikTokSoundClip):
            full_clip = self.full_clip.to_dict()
        else:
            full_clip = self.full_clip

        genres = self.genres

        music_id = self.music_id

        name = self.name

        preview_url = self.preview_url

        rank = self.rank

        thumbnail_url = self.thumbnail_url

        trending_clip: dict[str, Any] | None
        if isinstance(self.trending_clip, TikTokSoundClip):
            trending_clip = self.trending_clip.to_dict()
        else:
            trending_clip = self.trending_clip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "artist": artist,
                "duration_ms": duration_ms,
                "full_clip": full_clip,
                "genres": genres,
                "music_id": music_id,
                "name": name,
                "preview_url": preview_url,
                "rank": rank,
                "thumbnail_url": thumbnail_url,
                "trending_clip": trending_clip,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_sound_clip import TikTokSoundClip  # noqa: PLC0415

        d = dict(src_dict)
        artist = d.pop("artist")

        duration_ms = d.pop("duration_ms")

        def _parse_full_clip(data: object) -> None | TikTokSoundClip:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                full_clip_type_1 = TikTokSoundClip.from_dict(data)

                return full_clip_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TikTokSoundClip, data)

        full_clip = _parse_full_clip(d.pop("full_clip"))

        genres = cast(list[str], d.pop("genres"))

        music_id = d.pop("music_id")

        name = d.pop("name")

        preview_url = d.pop("preview_url")

        rank = d.pop("rank")

        thumbnail_url = d.pop("thumbnail_url")

        def _parse_trending_clip(data: object) -> None | TikTokSoundClip:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trending_clip_type_1 = TikTokSoundClip.from_dict(data)

                return trending_clip_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TikTokSoundClip, data)

        trending_clip = _parse_trending_clip(d.pop("trending_clip"))

        tik_tok_sound = cls(
            artist=artist,
            duration_ms=duration_ms,
            full_clip=full_clip,
            genres=genres,
            music_id=music_id,
            name=name,
            preview_url=preview_url,
            rank=rank,
            thumbnail_url=thumbnail_url,
            trending_clip=trending_clip,
        )

        tik_tok_sound.additional_properties = d
        return tik_tok_sound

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
