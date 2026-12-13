from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdTargeting")


@_attrs_define
class AdTargeting:
    """
    Attributes:
        age_max (int | Unset):  Example: 65.
        age_min (int | Unset):  Example: 18.
        behaviors (list[str] | Unset):
        demographics (list[str] | Unset):
        genders (list[str] | Unset): male, female; empty means all.
        interests (list[str] | Unset):
        keywords (list[str] | Unset):
        languages (list[str] | Unset):
        locations (list[str] | Unset):
        topics (list[str] | Unset):
    """

    age_max: int | Unset = UNSET
    age_min: int | Unset = UNSET
    behaviors: list[str] | Unset = UNSET
    demographics: list[str] | Unset = UNSET
    genders: list[str] | Unset = UNSET
    interests: list[str] | Unset = UNSET
    keywords: list[str] | Unset = UNSET
    languages: list[str] | Unset = UNSET
    locations: list[str] | Unset = UNSET
    topics: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        age_max = self.age_max

        age_min = self.age_min

        behaviors: list[str] | Unset = UNSET
        if not isinstance(self.behaviors, Unset):
            behaviors = self.behaviors

        demographics: list[str] | Unset = UNSET
        if not isinstance(self.demographics, Unset):
            demographics = self.demographics

        genders: list[str] | Unset = UNSET
        if not isinstance(self.genders, Unset):
            genders = self.genders

        interests: list[str] | Unset = UNSET
        if not isinstance(self.interests, Unset):
            interests = self.interests

        keywords: list[str] | Unset = UNSET
        if not isinstance(self.keywords, Unset):
            keywords = self.keywords

        languages: list[str] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = self.languages

        locations: list[str] | Unset = UNSET
        if not isinstance(self.locations, Unset):
            locations = self.locations

        topics: list[str] | Unset = UNSET
        if not isinstance(self.topics, Unset):
            topics = self.topics

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if age_max is not UNSET:
            field_dict["age_max"] = age_max
        if age_min is not UNSET:
            field_dict["age_min"] = age_min
        if behaviors is not UNSET:
            field_dict["behaviors"] = behaviors
        if demographics is not UNSET:
            field_dict["demographics"] = demographics
        if genders is not UNSET:
            field_dict["genders"] = genders
        if interests is not UNSET:
            field_dict["interests"] = interests
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if languages is not UNSET:
            field_dict["languages"] = languages
        if locations is not UNSET:
            field_dict["locations"] = locations
        if topics is not UNSET:
            field_dict["topics"] = topics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        age_max = d.pop("age_max", UNSET)

        age_min = d.pop("age_min", UNSET)

        behaviors = cast(list[str], d.pop("behaviors", UNSET))

        demographics = cast(list[str], d.pop("demographics", UNSET))

        genders = cast(list[str], d.pop("genders", UNSET))

        interests = cast(list[str], d.pop("interests", UNSET))

        keywords = cast(list[str], d.pop("keywords", UNSET))

        languages = cast(list[str], d.pop("languages", UNSET))

        locations = cast(list[str], d.pop("locations", UNSET))

        topics = cast(list[str], d.pop("topics", UNSET))

        ad_targeting = cls(
            age_max=age_max,
            age_min=age_min,
            behaviors=behaviors,
            demographics=demographics,
            genders=genders,
            interests=interests,
            keywords=keywords,
            languages=languages,
            locations=locations,
            topics=topics,
        )

        ad_targeting.additional_properties = d
        return ad_targeting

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
