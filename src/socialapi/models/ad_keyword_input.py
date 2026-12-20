from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_keyword_match_type import AdKeywordMatchType
from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AdKeywordInput")


@_attrs_define
class AdKeywordInput:
    """
    Attributes:
        match_type (AdKeywordMatchType):
        text (str): At most 80 characters and 10 words. Example: running shoes.
        ad_set_id (str | Unset): Required for a keyword. For a negative keyword, send ad_set_id or campaign_id. Example:
            156780000001.
        bid_amount (str | Unset): Highest price for one click, in the account currency. Google Ads uses it only when the
            campaign's bidding strategy takes keyword bids. Not for a negative keyword. Example: 1.20.
        campaign_id (str | Unset): Negative keywords only. Example: 21000000001.
        negative (bool | Unset): True to stop ads from showing on matching searches. Example: False.
        status (AdStatus | Unset):
    """

    match_type: AdKeywordMatchType
    text: str
    ad_set_id: str | Unset = UNSET
    bid_amount: str | Unset = UNSET
    campaign_id: str | Unset = UNSET
    negative: bool | Unset = UNSET
    status: AdStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        match_type = self.match_type.value

        text = self.text

        ad_set_id = self.ad_set_id

        bid_amount = self.bid_amount

        campaign_id = self.campaign_id

        negative = self.negative

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "match_type": match_type,
                "text": text,
            }
        )
        if ad_set_id is not UNSET:
            field_dict["ad_set_id"] = ad_set_id
        if bid_amount is not UNSET:
            field_dict["bid_amount"] = bid_amount
        if campaign_id is not UNSET:
            field_dict["campaign_id"] = campaign_id
        if negative is not UNSET:
            field_dict["negative"] = negative
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        match_type = AdKeywordMatchType(d.pop("match_type"))

        text = d.pop("text")

        ad_set_id = d.pop("ad_set_id", UNSET)

        bid_amount = d.pop("bid_amount", UNSET)

        campaign_id = d.pop("campaign_id", UNSET)

        negative = d.pop("negative", UNSET)

        _status = d.pop("status", UNSET)
        status: AdStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AdStatus(_status)

        ad_keyword_input = cls(
            match_type=match_type,
            text=text,
            ad_set_id=ad_set_id,
            bid_amount=bid_amount,
            campaign_id=campaign_id,
            negative=negative,
            status=status,
        )

        ad_keyword_input.additional_properties = d
        return ad_keyword_input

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
