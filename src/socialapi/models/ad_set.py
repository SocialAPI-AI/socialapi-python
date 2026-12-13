from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_review_status import AdReviewStatus
from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_set_raw import AdSetRaw
    from ..models.ad_targeting import AdTargeting


T = TypeVar("T", bound="AdSet")


@_attrs_define
class AdSet:
    """
    Attributes:
        campaign_id (str):  Example: 120210000000000001.
        id (str):  Example: 120210000000000002.
        name (str):  Example: US 25-44.
        platform_status (str):  Example: PAUSED.
        status (AdStatus):
        bid_amount (str | Unset):  Example: 1.20.
        billing_event (str | Unset):  Example: IMPRESSIONS.
        created_at (datetime.datetime | Unset):
        daily_budget (str | Unset):  Example: 25.00.
        end_time (datetime.datetime | Unset):
        lifetime_budget (str | Unset):  Example: 500.00.
        optimization_goal (str | Unset):  Example: LINK_CLICKS.
        raw (AdSetRaw | Unset):
        review_feedback (str | Unset):
        review_status (AdReviewStatus | Unset):
        start_time (datetime.datetime | Unset):
        targeting (AdTargeting | Unset):
        updated_at (datetime.datetime | Unset):
    """

    campaign_id: str
    id: str
    name: str
    platform_status: str
    status: AdStatus
    bid_amount: str | Unset = UNSET
    billing_event: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    daily_budget: str | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    lifetime_budget: str | Unset = UNSET
    optimization_goal: str | Unset = UNSET
    raw: AdSetRaw | Unset = UNSET
    review_feedback: str | Unset = UNSET
    review_status: AdReviewStatus | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    targeting: AdTargeting | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaign_id = self.campaign_id

        id = self.id

        name = self.name

        platform_status = self.platform_status

        status = self.status.value

        bid_amount = self.bid_amount

        billing_event = self.billing_event

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        daily_budget = self.daily_budget

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        lifetime_budget = self.lifetime_budget

        optimization_goal = self.optimization_goal

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        review_feedback = self.review_feedback

        review_status: str | Unset = UNSET
        if not isinstance(self.review_status, Unset):
            review_status = self.review_status.value

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        targeting: dict[str, Any] | Unset = UNSET
        if not isinstance(self.targeting, Unset):
            targeting = self.targeting.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "campaign_id": campaign_id,
                "id": id,
                "name": name,
                "platform_status": platform_status,
                "status": status,
            }
        )
        if bid_amount is not UNSET:
            field_dict["bid_amount"] = bid_amount
        if billing_event is not UNSET:
            field_dict["billing_event"] = billing_event
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if daily_budget is not UNSET:
            field_dict["daily_budget"] = daily_budget
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if lifetime_budget is not UNSET:
            field_dict["lifetime_budget"] = lifetime_budget
        if optimization_goal is not UNSET:
            field_dict["optimization_goal"] = optimization_goal
        if raw is not UNSET:
            field_dict["raw"] = raw
        if review_feedback is not UNSET:
            field_dict["review_feedback"] = review_feedback
        if review_status is not UNSET:
            field_dict["review_status"] = review_status
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if targeting is not UNSET:
            field_dict["targeting"] = targeting
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_set_raw import AdSetRaw  # noqa: PLC0415
        from ..models.ad_targeting import AdTargeting  # noqa: PLC0415

        d = dict(src_dict)
        campaign_id = d.pop("campaign_id")

        id = d.pop("id")

        name = d.pop("name")

        platform_status = d.pop("platform_status")

        status = AdStatus(d.pop("status"))

        bid_amount = d.pop("bid_amount", UNSET)

        billing_event = d.pop("billing_event", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        daily_budget = d.pop("daily_budget", UNSET)

        _end_time = d.pop("end_time", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time, Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)

        lifetime_budget = d.pop("lifetime_budget", UNSET)

        optimization_goal = d.pop("optimization_goal", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdSetRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdSetRaw.from_dict(_raw)

        review_feedback = d.pop("review_feedback", UNSET)

        _review_status = d.pop("review_status", UNSET)
        review_status: AdReviewStatus | Unset
        if isinstance(_review_status, Unset):
            review_status = UNSET
        else:
            review_status = AdReviewStatus(_review_status)

        _start_time = d.pop("start_time", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)

        _targeting = d.pop("targeting", UNSET)
        targeting: AdTargeting | Unset
        if isinstance(_targeting, Unset):
            targeting = UNSET
        else:
            targeting = AdTargeting.from_dict(_targeting)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        ad_set = cls(
            campaign_id=campaign_id,
            id=id,
            name=name,
            platform_status=platform_status,
            status=status,
            bid_amount=bid_amount,
            billing_event=billing_event,
            created_at=created_at,
            daily_budget=daily_budget,
            end_time=end_time,
            lifetime_budget=lifetime_budget,
            optimization_goal=optimization_goal,
            raw=raw,
            review_feedback=review_feedback,
            review_status=review_status,
            start_time=start_time,
            targeting=targeting,
            updated_at=updated_at,
        )

        ad_set.additional_properties = d
        return ad_set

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
