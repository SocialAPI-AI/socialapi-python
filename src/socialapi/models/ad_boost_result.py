from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_boost_result_raw import AdBoostResultRaw


T = TypeVar("T", bound="AdBoostResult")


@_attrs_define
class AdBoostResult:
    """
    Attributes:
        ad_id (str):  Example: 120210000000000003.
        ad_set_id (str):  Example: 120210000000000002.
        campaign_id (str):  Example: 120210000000000001.
        status (AdStatus):
        raw (AdBoostResultRaw | Unset):
    """

    ad_id: str
    ad_set_id: str
    campaign_id: str
    status: AdStatus
    raw: AdBoostResultRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ad_id = self.ad_id

        ad_set_id = self.ad_set_id

        campaign_id = self.campaign_id

        status = self.status.value

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ad_id": ad_id,
                "ad_set_id": ad_set_id,
                "campaign_id": campaign_id,
                "status": status,
            }
        )
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_boost_result_raw import AdBoostResultRaw  # noqa: PLC0415

        d = dict(src_dict)
        ad_id = d.pop("ad_id")

        ad_set_id = d.pop("ad_set_id")

        campaign_id = d.pop("campaign_id")

        status = AdStatus(d.pop("status"))

        _raw = d.pop("raw", UNSET)
        raw: AdBoostResultRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdBoostResultRaw.from_dict(_raw)

        ad_boost_result = cls(
            ad_id=ad_id,
            ad_set_id=ad_set_id,
            campaign_id=campaign_id,
            status=status,
            raw=raw,
        )

        ad_boost_result.additional_properties = d
        return ad_boost_result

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
