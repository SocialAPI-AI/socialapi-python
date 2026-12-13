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
    from ..models.ad_raw import AdRaw


T = TypeVar("T", bound="Ad")


@_attrs_define
class Ad:
    """
    Attributes:
        ad_set_id (str):  Example: 120210000000000002.
        id (str):  Example: 120210000000000003.
        name (str):  Example: Carousel A.
        platform_status (str):  Example: PAUSED.
        status (AdStatus):
        campaign_id (str | Unset):  Example: 120210000000000001.
        created_at (datetime.datetime | Unset):
        creative_id (str | Unset):  Example: 120210000000000004.
        raw (AdRaw | Unset):
        review_feedback (str | Unset):
        review_status (AdReviewStatus | Unset):
        updated_at (datetime.datetime | Unset):
    """

    ad_set_id: str
    id: str
    name: str
    platform_status: str
    status: AdStatus
    campaign_id: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    creative_id: str | Unset = UNSET
    raw: AdRaw | Unset = UNSET
    review_feedback: str | Unset = UNSET
    review_status: AdReviewStatus | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ad_set_id = self.ad_set_id

        id = self.id

        name = self.name

        platform_status = self.platform_status

        status = self.status.value

        campaign_id = self.campaign_id

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        creative_id = self.creative_id

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        review_feedback = self.review_feedback

        review_status: str | Unset = UNSET
        if not isinstance(self.review_status, Unset):
            review_status = self.review_status.value

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ad_set_id": ad_set_id,
                "id": id,
                "name": name,
                "platform_status": platform_status,
                "status": status,
            }
        )
        if campaign_id is not UNSET:
            field_dict["campaign_id"] = campaign_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if creative_id is not UNSET:
            field_dict["creative_id"] = creative_id
        if raw is not UNSET:
            field_dict["raw"] = raw
        if review_feedback is not UNSET:
            field_dict["review_feedback"] = review_feedback
        if review_status is not UNSET:
            field_dict["review_status"] = review_status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_raw import AdRaw  # noqa: PLC0415

        d = dict(src_dict)
        ad_set_id = d.pop("ad_set_id")

        id = d.pop("id")

        name = d.pop("name")

        platform_status = d.pop("platform_status")

        status = AdStatus(d.pop("status"))

        campaign_id = d.pop("campaign_id", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        creative_id = d.pop("creative_id", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdRaw.from_dict(_raw)

        review_feedback = d.pop("review_feedback", UNSET)

        _review_status = d.pop("review_status", UNSET)
        review_status: AdReviewStatus | Unset
        if isinstance(_review_status, Unset):
            review_status = UNSET
        else:
            review_status = AdReviewStatus(_review_status)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        ad = cls(
            ad_set_id=ad_set_id,
            id=id,
            name=name,
            platform_status=platform_status,
            status=status,
            campaign_id=campaign_id,
            created_at=created_at,
            creative_id=creative_id,
            raw=raw,
            review_feedback=review_feedback,
            review_status=review_status,
            updated_at=updated_at,
        )

        ad.additional_properties = d
        return ad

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
