from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_creative_raw import AdCreativeRaw


T = TypeVar("T", bound="AdCreative")


@_attrs_define
class AdCreative:
    """
    Attributes:
        id (str):  Example: 120210000000000004.
        body (str | Unset):  Example: Up to 40% off this week..
        call_to_action (str | Unset):  Example: SHOP_NOW.
        link_url (str | Unset):  Example: https://example.com/spring.
        media_ids (list[str] | Unset):
        name (str | Unset):  Example: Spring hero.
        post_id (str | Unset):  Example: 1234567890_9876543210.
        raw (AdCreativeRaw | Unset):
        title (str | Unset):  Example: Spring sale.
    """

    id: str
    body: str | Unset = UNSET
    call_to_action: str | Unset = UNSET
    link_url: str | Unset = UNSET
    media_ids: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    post_id: str | Unset = UNSET
    raw: AdCreativeRaw | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        body = self.body

        call_to_action = self.call_to_action

        link_url = self.link_url

        media_ids: list[str] | Unset = UNSET
        if not isinstance(self.media_ids, Unset):
            media_ids = self.media_ids

        name = self.name

        post_id = self.post_id

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if body is not UNSET:
            field_dict["body"] = body
        if call_to_action is not UNSET:
            field_dict["call_to_action"] = call_to_action
        if link_url is not UNSET:
            field_dict["link_url"] = link_url
        if media_ids is not UNSET:
            field_dict["media_ids"] = media_ids
        if name is not UNSET:
            field_dict["name"] = name
        if post_id is not UNSET:
            field_dict["post_id"] = post_id
        if raw is not UNSET:
            field_dict["raw"] = raw
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_creative_raw import AdCreativeRaw  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        body = d.pop("body", UNSET)

        call_to_action = d.pop("call_to_action", UNSET)

        link_url = d.pop("link_url", UNSET)

        media_ids = cast(list[str], d.pop("media_ids", UNSET))

        name = d.pop("name", UNSET)

        post_id = d.pop("post_id", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdCreativeRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdCreativeRaw.from_dict(_raw)

        title = d.pop("title", UNSET)

        ad_creative = cls(
            id=id,
            body=body,
            call_to_action=call_to_action,
            link_url=link_url,
            media_ids=media_ids,
            name=name,
            post_id=post_id,
            raw=raw,
            title=title,
        )

        ad_creative.additional_properties = d
        return ad_creative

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
