from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_boost_request_options import AdBoostRequestOptions
    from ..models.ad_targeting import AdTargeting


T = TypeVar("T", bound="AdBoostRequest")


@_attrs_define
class AdBoostRequest:
    """
    Attributes:
        daily_budget (str | Unset):  Example: 10.00.
        end_time (datetime.datetime | Unset):
        lifetime_budget (str | Unset):  Example: 100.00.
        name (str | Unset):  Example: Boost: spring post.
        objective (str | Unset):  Example: OUTCOME_ENGAGEMENT.
        options (AdBoostRequestOptions | Unset):
        platform_post_id (str | Unset): The platform's own post id, for a post not published through SocialAPI.ai.
            Example: 1234567890_9876543210.
        post_id (str | Unset): SocialAPI.ai post id of a published post on a platform this ad account can promote
            (Facebook or Instagram for meta_ads, TikTok for tiktok_ads). Example: 9b2f6c1e-4a3d-4c1b-8f0e-2d5a7b9c1e3f.
        source_platform (str | Unset): Where platform_post_id lives: facebook, instagram or tiktok. Example: facebook.
        start_time (datetime.datetime | Unset):
        status (AdStatus | Unset):
        targeting (AdTargeting | Unset):
    """

    daily_budget: str | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    lifetime_budget: str | Unset = UNSET
    name: str | Unset = UNSET
    objective: str | Unset = UNSET
    options: AdBoostRequestOptions | Unset = UNSET
    platform_post_id: str | Unset = UNSET
    post_id: str | Unset = UNSET
    source_platform: str | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    status: AdStatus | Unset = UNSET
    targeting: AdTargeting | Unset = UNSET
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

        platform_post_id = self.platform_post_id

        post_id = self.post_id

        source_platform = self.source_platform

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
        if platform_post_id is not UNSET:
            field_dict["platform_post_id"] = platform_post_id
        if post_id is not UNSET:
            field_dict["post_id"] = post_id
        if source_platform is not UNSET:
            field_dict["source_platform"] = source_platform
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if status is not UNSET:
            field_dict["status"] = status
        if targeting is not UNSET:
            field_dict["targeting"] = targeting

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_boost_request_options import AdBoostRequestOptions  # noqa: PLC0415
        from ..models.ad_targeting import AdTargeting  # noqa: PLC0415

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
        options: AdBoostRequestOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = AdBoostRequestOptions.from_dict(_options)

        platform_post_id = d.pop("platform_post_id", UNSET)

        post_id = d.pop("post_id", UNSET)

        source_platform = d.pop("source_platform", UNSET)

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

        ad_boost_request = cls(
            daily_budget=daily_budget,
            end_time=end_time,
            lifetime_budget=lifetime_budget,
            name=name,
            objective=objective,
            options=options,
            platform_post_id=platform_post_id,
            post_id=post_id,
            source_platform=source_platform,
            start_time=start_time,
            status=status,
            targeting=targeting,
        )

        ad_boost_request.additional_properties = d
        return ad_boost_request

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
