from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_query_result_rows_item import AdQueryResultRowsItem


T = TypeVar("T", bound="AdQueryResult")


@_attrs_define
class AdQueryResult:
    """
    Attributes:
        next_cursor (str | Unset):
        rows (list[AdQueryResultRowsItem] | Unset):
    """

    next_cursor: str | Unset = UNSET
    rows: list[AdQueryResultRowsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_cursor = self.next_cursor

        rows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor
        if rows is not UNSET:
            field_dict["rows"] = rows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_query_result_rows_item import AdQueryResultRowsItem  # noqa: PLC0415

        d = dict(src_dict)
        next_cursor = d.pop("next_cursor", UNSET)

        _rows = d.pop("rows", UNSET)
        rows: list[AdQueryResultRowsItem] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = AdQueryResultRowsItem.from_dict(rows_item_data)

                rows.append(rows_item)

        ad_query_result = cls(
            next_cursor=next_cursor,
            rows=rows,
        )

        ad_query_result.additional_properties = d
        return ad_query_result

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
