from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.twitter_article_entity_value import TwitterArticleEntityValue


T = TypeVar("T", bound="TwitterArticleEntity")


@_attrs_define
class TwitterArticleEntity:
    """
    Attributes:
        key (Any): The key the blocks refer to.
        value (TwitterArticleEntityValue): The entity, as X documents it: https://docs.x.com/x-api/articles/introduction
    """

    key: Any
    value: TwitterArticleEntityValue
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        value = self.value.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.twitter_article_entity_value import TwitterArticleEntityValue  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        value = TwitterArticleEntityValue.from_dict(d.pop("value"))

        twitter_article_entity = cls(
            key=key,
            value=value,
        )

        twitter_article_entity.additional_properties = d
        return twitter_article_entity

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
