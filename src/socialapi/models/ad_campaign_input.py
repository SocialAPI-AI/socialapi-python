from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_campaign_input_options import AdCampaignInputOptions


T = TypeVar("T", bound="AdCampaignInput")


@_attrs_define
class AdCampaignInput:
    """
    Attributes:
        daily_budget (str | Unset):  Example: 25.00.
        end_time (datetime.datetime | Unset):
        lifetime_budget (str | Unset):  Example: 500.00.
        name (str | Unset):  Example: Spring sale.
        objective (str | Unset): Platform objective, such as OUTCOME_TRAFFIC (Meta), TRAFFIC (TikTok) or an advertising
            channel type (Google). Example: OUTCOME_TRAFFIC.
        options (AdCampaignInputOptions | Unset):
        start_time (datetime.datetime | Unset):
        status (AdStatus | Unset):
    """

    daily_budget: str | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    lifetime_budget: str | Unset = UNSET
    name: str | Unset = UNSET
    objective: str | Unset = UNSET
    options: AdCampaignInputOptions | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    status: AdStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        daily_budget = self.daily_budget

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        lifetime_budget = self.lifetime_budget

        name = self.name

        objective = self.objective

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if daily_budget is not UNSET:
            field_dict["daily_budget"] = daily_budget
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if lifetime_budget is not UNSET:
            field_dict["lifetime_budget"] = lifetime_budget
        if name is not UNSET:
            field_dict["name"] = name
        if objective is not UNSET:
            field_dict["objective"] = objective
        if options is not UNSET:
            field_dict["options"] = options
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_campaign_input_options import AdCampaignInputOptions  # noqa: PLC0415

        d = dict(src_dict)
        daily_budget = d.pop("daily_budget", UNSET)

        _end_time = d.pop("end_time", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time, Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)

        lifetime_budget = d.pop("lifetime_budget", UNSET)

        name = d.pop("name", UNSET)

        objective = d.pop("objective", UNSET)

        _options = d.pop("options", UNSET)
        options: AdCampaignInputOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = AdCampaignInputOptions.from_dict(_options)

        _start_time = d.pop("start_time", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)

        _status = d.pop("status", UNSET)
        status: AdStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AdStatus(_status)

        ad_campaign_input = cls(
            daily_budget=daily_budget,
            end_time=end_time,
            lifetime_budget=lifetime_budget,
            name=name,
            objective=objective,
            options=options,
            start_time=start_time,
            status=status,
        )

        ad_campaign_input.additional_properties = d
        return ad_campaign_input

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
