from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdLeadWebhook")


@_attrs_define
class AdLeadWebhook:
    """
    Attributes:
        key (str): Webhook key to enter next to the URL. It belongs to this connected account: keep it confidential.
            Example: 4f1c2a9b7e6d5c3f8a0b1e2d4c6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f.
        url (str): Webhook URL to enter on the lead form. Example: https://api.social-
            api.ai/v1/webhooks/ads/google_ads?account_id=acc_01HZ9X3Q4R5M6N7P8V2K0W1J.
    """

    key: str
    url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        url = d.pop("url")

        ad_lead_webhook = cls(
            key=key,
            url=url,
        )

        ad_lead_webhook.additional_properties = d
        return ad_lead_webhook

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
