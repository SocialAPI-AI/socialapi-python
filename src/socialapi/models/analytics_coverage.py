from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalyticsCoverage")


@_attrs_define
class AnalyticsCoverage:
    """
    Attributes:
        days_counted (int): DaysCounted is how many of those days have at least one point. Example: 28.
        days_total (int): DaysTotal is how many days the range spans. Example: 30.
        subjects_counted (int): SubjectsCounted is how many of them have at least one point in the range. Example: 2.
        subjects_total (int): SubjectsTotal is how many accounts, pages or post targets the response covers. Example: 3.
        history_cut_before (str | Unset): HistoryCutBefore is present when your plan's analytics history depth moved the
            start of the range: it is the first day served, and from is set to it. Days before it are not included. A higher
            plan serves a longer history. Example: 2026-12-03.
    """

    days_counted: int
    days_total: int
    subjects_counted: int
    subjects_total: int
    history_cut_before: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days_counted = self.days_counted

        days_total = self.days_total

        subjects_counted = self.subjects_counted

        subjects_total = self.subjects_total

        history_cut_before = self.history_cut_before

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "days_counted": days_counted,
                "days_total": days_total,
                "subjects_counted": subjects_counted,
                "subjects_total": subjects_total,
            }
        )
        if history_cut_before is not UNSET:
            field_dict["history_cut_before"] = history_cut_before

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        days_counted = d.pop("days_counted")

        days_total = d.pop("days_total")

        subjects_counted = d.pop("subjects_counted")

        subjects_total = d.pop("subjects_total")

        history_cut_before = d.pop("history_cut_before", UNSET)

        analytics_coverage = cls(
            days_counted=days_counted,
            days_total=days_total,
            subjects_counted=subjects_counted,
            subjects_total=subjects_total,
            history_cut_before=history_cut_before,
        )

        analytics_coverage.additional_properties = d
        return analytics_coverage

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
