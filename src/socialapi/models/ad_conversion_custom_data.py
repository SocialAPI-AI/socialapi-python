from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdConversionCustomData")


@_attrs_define
class AdConversionCustomData:
    """
    Attributes:
        content_ids (list[str] | Unset):
        content_type (str | Unset):
        currency (str | Unset):  Example: USD.
        num_items (int | Unset):
        order_id (str | Unset):
        value (str | Unset): Decimal string in Currency's major unit. Example: 49.90.
    """

    content_ids: list[str] | Unset = UNSET
    content_type: str | Unset = UNSET
    currency: str | Unset = UNSET
    num_items: int | Unset = UNSET
    order_id: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content_ids: list[str] | Unset = UNSET
        if not isinstance(self.content_ids, Unset):
            content_ids = self.content_ids

        content_type = self.content_type

        currency = self.currency

        num_items = self.num_items

        order_id = self.order_id

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if content_ids is not UNSET:
            field_dict["content_ids"] = content_ids
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if currency is not UNSET:
            field_dict["currency"] = currency
        if num_items is not UNSET:
            field_dict["num_items"] = num_items
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_ids = cast(list[str], d.pop("content_ids", UNSET))

        content_type = d.pop("content_type", UNSET)

        currency = d.pop("currency", UNSET)

        num_items = d.pop("num_items", UNSET)

        order_id = d.pop("order_id", UNSET)

        value = d.pop("value", UNSET)

        ad_conversion_custom_data = cls(
            content_ids=content_ids,
            content_type=content_type,
            currency=currency,
            num_items=num_items,
            order_id=order_id,
            value=value,
        )

        ad_conversion_custom_data.additional_properties = d
        return ad_conversion_custom_data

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
