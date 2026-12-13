from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_lead_field import AdLeadField
    from ..models.ad_lead_raw import AdLeadRaw


T = TypeVar("T", bound="AdLead")


@_attrs_define
class AdLead:
    """
    Attributes:
        form_id (str):  Example: 1234567890.
        id (str):  Example: 9876543210.
        ad_id (str | Unset):
        campaign_id (str | Unset):
        created_at (datetime.datetime | Unset):
        fields (list[AdLeadField] | Unset):
        raw (AdLeadRaw | Unset):
    """

    form_id: str
    id: str
    ad_id: str | Unset = UNSET
    campaign_id: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    fields: list[AdLeadField] | Unset = UNSET
    raw: AdLeadRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        form_id = self.form_id

        id = self.id

        ad_id = self.ad_id

        campaign_id = self.campaign_id

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "form_id": form_id,
                "id": id,
            }
        )
        if ad_id is not UNSET:
            field_dict["ad_id"] = ad_id
        if campaign_id is not UNSET:
            field_dict["campaign_id"] = campaign_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if fields is not UNSET:
            field_dict["fields"] = fields
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_lead_field import AdLeadField  # noqa: PLC0415
        from ..models.ad_lead_raw import AdLeadRaw  # noqa: PLC0415

        d = dict(src_dict)
        form_id = d.pop("form_id")

        id = d.pop("id")

        ad_id = d.pop("ad_id", UNSET)

        campaign_id = d.pop("campaign_id", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _fields = d.pop("fields", UNSET)
        fields: list[AdLeadField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = AdLeadField.from_dict(fields_item_data)

                fields.append(fields_item)

        _raw = d.pop("raw", UNSET)
        raw: AdLeadRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdLeadRaw.from_dict(_raw)

        ad_lead = cls(
            form_id=form_id,
            id=id,
            ad_id=ad_id,
            campaign_id=campaign_id,
            created_at=created_at,
            fields=fields,
            raw=raw,
        )

        ad_lead.additional_properties = d
        return ad_lead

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
