from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_keyword_match_type import AdKeywordMatchType
from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_keyword_raw import AdKeywordRaw


T = TypeVar("T", bound="AdKeyword")


@_attrs_define
class AdKeyword:
    """
    Attributes:
        campaign_id (str): The campaign the keyword is in, directly or through its ad set. Example: 21000000001.
        id (str):  Example: 156780000001~300000000501.
        match_type (AdKeywordMatchType):
        negative (bool):  Example: False.
        text (str):  Example: running shoes.
        ad_set_id (str | Unset): Absent for a negative keyword that belongs to a campaign. Example: 156780000001.
        bid_amount (str | Unset): The keyword's own bid, in the account currency. Absent when the keyword has none and
            uses the bid of its ad set. Example: 1.20.
        platform_status (str | Unset): Absent for a negative keyword. Example: PAUSED.
        raw (AdKeywordRaw | Unset):
        status (AdStatus | Unset):
    """

    campaign_id: str
    id: str
    match_type: AdKeywordMatchType
    negative: bool
    text: str
    ad_set_id: str | Unset = UNSET
    bid_amount: str | Unset = UNSET
    platform_status: str | Unset = UNSET
    raw: AdKeywordRaw | Unset = UNSET
    status: AdStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaign_id = self.campaign_id

        id = self.id

        match_type = self.match_type.value

        negative = self.negative

        text = self.text

        ad_set_id = self.ad_set_id

        bid_amount = self.bid_amount

        platform_status = self.platform_status

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "campaign_id": campaign_id,
                "id": id,
                "match_type": match_type,
                "negative": negative,
                "text": text,
            }
        )
        if ad_set_id is not UNSET:
            field_dict["ad_set_id"] = ad_set_id
        if bid_amount is not UNSET:
            field_dict["bid_amount"] = bid_amount
        if platform_status is not UNSET:
            field_dict["platform_status"] = platform_status
        if raw is not UNSET:
            field_dict["raw"] = raw
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_keyword_raw import AdKeywordRaw  # noqa: PLC0415

        d = dict(src_dict)
        campaign_id = d.pop("campaign_id")

        id = d.pop("id")

        match_type = AdKeywordMatchType(d.pop("match_type"))

        negative = d.pop("negative")

        text = d.pop("text")

        ad_set_id = d.pop("ad_set_id", UNSET)

        bid_amount = d.pop("bid_amount", UNSET)

        platform_status = d.pop("platform_status", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: AdKeywordRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdKeywordRaw.from_dict(_raw)

        _status = d.pop("status", UNSET)
        status: AdStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AdStatus(_status)

        ad_keyword = cls(
            campaign_id=campaign_id,
            id=id,
            match_type=match_type,
            negative=negative,
            text=text,
            ad_set_id=ad_set_id,
            bid_amount=bid_amount,
            platform_status=platform_status,
            raw=raw,
            status=status,
        )

        ad_keyword.additional_properties = d
        return ad_keyword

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
