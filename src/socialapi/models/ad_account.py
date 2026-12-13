from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ad_status import AdStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_account_raw import AdAccountRaw


T = TypeVar("T", bound="AdAccount")


@_attrs_define
class AdAccount:
    """
    Attributes:
        currency (str): ISO 4217 currency every money field of this account is in. Example: USD.
        id (str):  Example: act_1234567890.
        name (str):  Example: Acme Store.
        platform_status (str):  Example: ACTIVE.
        status (AdStatus):
        timezone (str): IANA time zone insights dates are reported in. Example: America/New_York.
        raw (AdAccountRaw | Unset):
    """

    currency: str
    id: str
    name: str
    platform_status: str
    status: AdStatus
    timezone: str
    raw: AdAccountRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        id = self.id

        name = self.name

        platform_status = self.platform_status

        status = self.status.value

        timezone = self.timezone

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "id": id,
                "name": name,
                "platform_status": platform_status,
                "status": status,
                "timezone": timezone,
            }
        )
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_account_raw import AdAccountRaw  # noqa: PLC0415

        d = dict(src_dict)
        currency = d.pop("currency")

        id = d.pop("id")

        name = d.pop("name")

        platform_status = d.pop("platform_status")

        status = AdStatus(d.pop("status"))

        timezone = d.pop("timezone")

        _raw = d.pop("raw", UNSET)
        raw: AdAccountRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdAccountRaw.from_dict(_raw)

        ad_account = cls(
            currency=currency,
            id=id,
            name=name,
            platform_status=platform_status,
            status=status,
            timezone=timezone,
            raw=raw,
        )

        ad_account.additional_properties = d
        return ad_account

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
