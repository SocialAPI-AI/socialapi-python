from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.twitter_article_block import TwitterArticleBlock
    from ..models.twitter_article_entity import TwitterArticleEntity


T = TypeVar("T", bound="TwitterArticleContent")


@_attrs_define
class TwitterArticleContent:
    """
    Attributes:
        blocks (list[TwitterArticleBlock]): The paragraphs, headings, lists and quotes, in order. At least one.
        entities (list[TwitterArticleEntity] | Unset): What the text refers to: links, embedded posts, images, dividers,
            code. A block points at one with entity_ranges. Omit it for plain text.
    """

    blocks: list[TwitterArticleBlock]
    entities: list[TwitterArticleEntity] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item = blocks_item_data.to_dict()
            blocks.append(blocks_item)

        entities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entities, Unset):
            entities = []
            for entities_item_data in self.entities:
                entities_item = entities_item_data.to_dict()
                entities.append(entities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "blocks": blocks,
            }
        )
        if entities is not UNSET:
            field_dict["entities"] = entities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.twitter_article_block import TwitterArticleBlock  # noqa: PLC0415
        from ..models.twitter_article_entity import TwitterArticleEntity  # noqa: PLC0415

        d = dict(src_dict)
        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:
            blocks_item = TwitterArticleBlock.from_dict(blocks_item_data)

            blocks.append(blocks_item)

        _entities = d.pop("entities", UNSET)
        entities: list[TwitterArticleEntity] | Unset = UNSET
        if _entities is not UNSET:
            entities = []
            for entities_item_data in _entities:
                entities_item = TwitterArticleEntity.from_dict(entities_item_data)

                entities.append(entities_item)

        twitter_article_content = cls(
            blocks=blocks,
            entities=entities,
        )

        twitter_article_content.additional_properties = d
        return twitter_article_content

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
