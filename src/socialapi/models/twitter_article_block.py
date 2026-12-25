from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.twitter_article_block_type import TwitterArticleBlockType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.twitter_article_block_data import TwitterArticleBlockData
    from ..models.twitter_article_entity_range import TwitterArticleEntityRange
    from ..models.twitter_article_style_range import TwitterArticleStyleRange


T = TypeVar("T", bound="TwitterArticleBlock")


@_attrs_define
class TwitterArticleBlock:
    """
    Attributes:
        text (str): The text of the block. Example: We shipped three things this month..
        type_ (TwitterArticleBlockType):
        data (TwitterArticleBlockData | Unset): Extra block data, as X documents it:
            https://docs.x.com/x-api/articles/introduction
        entity_ranges (list[TwitterArticleEntityRange] | Unset): The parts of the text that refer to an entry of
            entities.
        inline_style_ranges (list[TwitterArticleStyleRange] | Unset): The parts of the text shown in bold, italic or
            strikethrough.
        key (str | Unset):
    """

    text: str
    type_: TwitterArticleBlockType
    data: TwitterArticleBlockData | Unset = UNSET
    entity_ranges: list[TwitterArticleEntityRange] | Unset = UNSET
    inline_style_ranges: list[TwitterArticleStyleRange] | Unset = UNSET
    key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        type_ = self.type_.value

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        entity_ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entity_ranges, Unset):
            entity_ranges = []
            for entity_ranges_item_data in self.entity_ranges:
                entity_ranges_item = entity_ranges_item_data.to_dict()
                entity_ranges.append(entity_ranges_item)

        inline_style_ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inline_style_ranges, Unset):
            inline_style_ranges = []
            for inline_style_ranges_item_data in self.inline_style_ranges:
                inline_style_ranges_item = inline_style_ranges_item_data.to_dict()
                inline_style_ranges.append(inline_style_ranges_item)

        key = self.key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "text": text,
                "type": type_,
            }
        )
        if data is not UNSET:
            field_dict["data"] = data
        if entity_ranges is not UNSET:
            field_dict["entity_ranges"] = entity_ranges
        if inline_style_ranges is not UNSET:
            field_dict["inline_style_ranges"] = inline_style_ranges
        if key is not UNSET:
            field_dict["key"] = key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.twitter_article_block_data import TwitterArticleBlockData  # noqa: PLC0415
        from ..models.twitter_article_entity_range import TwitterArticleEntityRange  # noqa: PLC0415
        from ..models.twitter_article_style_range import TwitterArticleStyleRange  # noqa: PLC0415

        d = dict(src_dict)
        text = d.pop("text")

        type_ = TwitterArticleBlockType(d.pop("type"))

        _data = d.pop("data", UNSET)
        data: TwitterArticleBlockData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = TwitterArticleBlockData.from_dict(_data)

        _entity_ranges = d.pop("entity_ranges", UNSET)
        entity_ranges: list[TwitterArticleEntityRange] | Unset = UNSET
        if _entity_ranges is not UNSET:
            entity_ranges = []
            for entity_ranges_item_data in _entity_ranges:
                entity_ranges_item = TwitterArticleEntityRange.from_dict(entity_ranges_item_data)

                entity_ranges.append(entity_ranges_item)

        _inline_style_ranges = d.pop("inline_style_ranges", UNSET)
        inline_style_ranges: list[TwitterArticleStyleRange] | Unset = UNSET
        if _inline_style_ranges is not UNSET:
            inline_style_ranges = []
            for inline_style_ranges_item_data in _inline_style_ranges:
                inline_style_ranges_item = TwitterArticleStyleRange.from_dict(inline_style_ranges_item_data)

                inline_style_ranges.append(inline_style_ranges_item)

        key = d.pop("key", UNSET)

        twitter_article_block = cls(
            text=text,
            type_=type_,
            data=data,
            entity_ranges=entity_ranges,
            inline_style_ranges=inline_style_ranges,
            key=key,
        )

        twitter_article_block.additional_properties = d
        return twitter_article_block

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
