from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_set_input_options import AdSetInputOptions
    from ..models.ad_targeting import AdTargeting


T = TypeVar("T", bound="AdSetInput")


@_attrs_define
class AdSetInput:
    """
    Attributes:
        bid_amount (str | Unset):  Example: 1.20.
        billing_event (str | Unset):  Example: IMPRESSIONS.
        campaign_id (str | Unset):  Example: 120210000000000001.
        daily_budget (str | Unset):  Example: 25.00.
        end_time (datetime.datetime | Unset):
        lifetime_budget (str | Unset):  Example: 500.00.
        name (str | Unset):  Example: US 25-44.
        optimization_goal (str | Unset):  Example: LINK_CLICKS.
        options (AdSetInputOptions | Unset):
        start_time (datetime.datetime | Unset):
        status (AdStatus | Unset):
        targeting (AdTargeting | Unset):
    """

    bid_amount: str | Unset = UNSET
    billing_event: str | Unset = UNSET
    campaign_id: str | Unset = UNSET
    daily_budget: str | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    lifetime_budget: str | Unset = UNSET
    name: str | Unset = UNSET
    optimization_goal: str | Unset = UNSET
    options: AdSetInputOptions | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    status: AdStatus | Unset = UNSET
    targeting: AdTargeting | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bid_amount = self.bid_amount

        billing_event = self.billing_event

        campaign_id = self.campaign_id

        daily_budget = self.daily_budget

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        lifetime_budget = self.lifetime_budget

        name = self.name

        optimization_goal = self.optimization_goal

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        targeting: dict[str, Any] | Unset = UNSET
        if not isinstance(self.targeting, Unset):
            targeting = self.targeting.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bid_amount is not UNSET:
            field_dict["bid_amount"] = bid_amount
        if billing_event is not UNSET:
            field_dict["billing_event"] = billing_event
        if campaign_id is not UNSET:
            field_dict["campaign_id"] = campaign_id
        if daily_budget is not UNSET:
            field_dict["daily_budget"] = daily_budget
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if lifetime_budget is not UNSET:
            field_dict["lifetime_budget"] = lifetime_budget
        if name is not UNSET:
            field_dict["name"] = name
        if optimization_goal is not UNSET:
            field_dict["optimization_goal"] = optimization_goal
        if options is not UNSET:
            field_dict["options"] = options
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if status is not UNSET:
            field_dict["status"] = status
        if targeting is not UNSET:
            field_dict["targeting"] = targeting

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_set_input_options import AdSetInputOptions  # noqa: PLC0415
        from ..models.ad_targeting import AdTargeting  # noqa: PLC0415

        d = dict(src_dict)
        bid_amount = d.pop("bid_amount", UNSET)

        billing_event = d.pop("billing_event", UNSET)

        campaign_id = d.pop("campaign_id", UNSET)

        daily_budget = d.pop("daily_budget", UNSET)

        _end_time = d.pop("end_time", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time, Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)

        lifetime_budget = d.pop("lifetime_budget", UNSET)

        name = d.pop("name", UNSET)

        optimization_goal = d.pop("optimization_goal", UNSET)

        _options = d.pop("options", UNSET)
        options: AdSetInputOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = AdSetInputOptions.from_dict(_options)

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

        _targeting = d.pop("targeting", UNSET)
        targeting: AdTargeting | Unset
        if isinstance(_targeting, Unset):
            targeting = UNSET
        else:
            targeting = AdTargeting.from_dict(_targeting)

        ad_set_input = cls(
            bid_amount=bid_amount,
            billing_event=billing_event,
            campaign_id=campaign_id,
            daily_budget=daily_budget,
            end_time=end_time,
            lifetime_budget=lifetime_budget,
            name=name,
            optimization_goal=optimization_goal,
            options=options,
            start_time=start_time,
            status=status,
            targeting=targeting,
        )

        ad_set_input.additional_properties = d
        return ad_set_input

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
