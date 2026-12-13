from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_object_type import AdObjectType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_insights_record_breakdowns import AdInsightsRecordBreakdowns
    from ..models.ad_insights_record_metrics import AdInsightsRecordMetrics
    from ..models.ad_insights_record_raw import AdInsightsRecordRaw


T = TypeVar("T", bound="AdInsightsRecord")


@_attrs_define
class AdInsightsRecord:
    """
    Attributes:
        date_start (datetime.date): YYYY-MM-DD in the ad account time zone. Example: 2026-12-01.
        date_stop (datetime.date):  Example: 2026-12-01.
        level (AdObjectType):
        object_id (str):  Example: 120210000000000001.
        breakdowns (AdInsightsRecordBreakdowns | Unset): Values of the requested breakdowns for this row, keyed by
            breakdown name.
        clicks (str | Unset):  Example: 312.
        conversions (str | Unset):  Example: 17.
        cpc (str | Unset):  Example: 0.27.
        cpm (str | Unset):  Example: 8.06.
        ctr (str | Unset):  Example: 2.98.
        impressions (str | Unset):  Example: 10450.
        metrics (AdInsightsRecordMetrics | Unset): Requested metrics outside the fields above, keyed by metric name.
        object_name (str | Unset):  Example: Spring sale.
        raw (AdInsightsRecordRaw | Unset):
        reach (str | Unset):  Example: 8120.
        spend (str | Unset):  Example: 84.20.
    """

    date_start: datetime.date
    date_stop: datetime.date
    level: AdObjectType
    object_id: str
    breakdowns: AdInsightsRecordBreakdowns | Unset = UNSET
    clicks: str | Unset = UNSET
    conversions: str | Unset = UNSET
    cpc: str | Unset = UNSET
    cpm: str | Unset = UNSET
    ctr: str | Unset = UNSET
    impressions: str | Unset = UNSET
    metrics: AdInsightsRecordMetrics | Unset = UNSET
    object_name: str | Unset = UNSET
    raw: AdInsightsRecordRaw | Unset = UNSET
    reach: str | Unset = UNSET
    spend: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date_start = self.date_start.isoformat()

        date_stop = self.date_stop.isoformat()

        level = self.level.value

        object_id = self.object_id

        breakdowns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.breakdowns, Unset):
            breakdowns = self.breakdowns.to_dict()

        clicks = self.clicks

        conversions = self.conversions

        cpc = self.cpc

        cpm = self.cpm

        ctr = self.ctr

        impressions = self.impressions

        metrics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics, Unset):
            metrics = self.metrics.to_dict()

        object_name = self.object_name

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        reach = self.reach

        spend = self.spend

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date_start": date_start,
                "date_stop": date_stop,
                "level": level,
                "object_id": object_id,
            }
        )
        if breakdowns is not UNSET:
            field_dict["breakdowns"] = breakdowns
        if clicks is not UNSET:
            field_dict["clicks"] = clicks
        if conversions is not UNSET:
            field_dict["conversions"] = conversions
        if cpc is not UNSET:
            field_dict["cpc"] = cpc
        if cpm is not UNSET:
            field_dict["cpm"] = cpm
        if ctr is not UNSET:
            field_dict["ctr"] = ctr
        if impressions is not UNSET:
            field_dict["impressions"] = impressions
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if object_name is not UNSET:
            field_dict["object_name"] = object_name
        if raw is not UNSET:
            field_dict["raw"] = raw
        if reach is not UNSET:
            field_dict["reach"] = reach
        if spend is not UNSET:
            field_dict["spend"] = spend

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_insights_record_breakdowns import AdInsightsRecordBreakdowns  # noqa: PLC0415
        from ..models.ad_insights_record_metrics import AdInsightsRecordMetrics  # noqa: PLC0415
        from ..models.ad_insights_record_raw import AdInsightsRecordRaw  # noqa: PLC0415

        d = dict(src_dict)
        date_start = datetime.date.fromisoformat(d.pop("date_start"))

        date_stop = datetime.date.fromisoformat(d.pop("date_stop"))

        level = AdObjectType(d.pop("level"))

        object_id = d.pop("object_id")

        _breakdowns = d.pop("breakdowns", UNSET)
        breakdowns: AdInsightsRecordBreakdowns | Unset
        if isinstance(_breakdowns, Unset):
            breakdowns = UNSET
        else:
            breakdowns = AdInsightsRecordBreakdowns.from_dict(_breakdowns)

        clicks = d.pop("clicks", UNSET)

        conversions = d.pop("conversions", UNSET)

        cpc = d.pop("cpc", UNSET)

        cpm = d.pop("cpm", UNSET)

        ctr = d.pop("ctr", UNSET)

        impressions = d.pop("impressions", UNSET)

        _metrics = d.pop("metrics", UNSET)
        metrics: AdInsightsRecordMetrics | Unset
        if isinstance(_metrics, Unset):
            metrics = UNSET
        else:
            metrics = AdInsightsRecordMetrics.from_dict(_metrics)

        object_name = d.pop("object_name", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdInsightsRecordRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdInsightsRecordRaw.from_dict(_raw)

        reach = d.pop("reach", UNSET)

        spend = d.pop("spend", UNSET)

        ad_insights_record = cls(
            date_start=date_start,
            date_stop=date_stop,
            level=level,
            object_id=object_id,
            breakdowns=breakdowns,
            clicks=clicks,
            conversions=conversions,
            cpc=cpc,
            cpm=cpm,
            ctr=ctr,
            impressions=impressions,
            metrics=metrics,
            object_name=object_name,
            raw=raw,
            reach=reach,
            spend=spend,
        )

        ad_insights_record.additional_properties = d
        return ad_insights_record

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
