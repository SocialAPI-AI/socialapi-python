from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.analytics_coverage import AnalyticsCoverage
    from ..models.metric_series import MetricSeries


T = TypeVar("T", bound="AnalyticsResponse")


@_attrs_define
class AnalyticsResponse:
    """
    Attributes:
        coverage (AnalyticsCoverage):
        from_ (str): From and To are the resolved range, echoed so a caller that named neither
            knows what it got. Example: 2026-08-21.
        series (list[MetricSeries]):
        to (str):  Example: 2026-09-19.
    """

    coverage: AnalyticsCoverage
    from_: str
    series: list[MetricSeries]
    to: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        coverage = self.coverage.to_dict()

        from_ = self.from_

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        to = self.to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "coverage": coverage,
                "from": from_,
                "series": series,
                "to": to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analytics_coverage import AnalyticsCoverage  # noqa: PLC0415
        from ..models.metric_series import MetricSeries  # noqa: PLC0415

        d = dict(src_dict)
        coverage = AnalyticsCoverage.from_dict(d.pop("coverage"))

        from_ = d.pop("from")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = MetricSeries.from_dict(series_item_data)

            series.append(series_item)

        to = d.pop("to")

        analytics_response = cls(
            coverage=coverage,
            from_=from_,
            series=series,
            to=to,
        )

        analytics_response.additional_properties = d
        return analytics_response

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
