from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdConversionUserData")


@_attrs_define
class AdConversionUserData:
    """
    Attributes:
        browser_id (str | Unset): Platform browser id: fbp (Meta), ttp (TikTok).
        click_id (str | Unset): Platform click id: fbc (Meta), gclid (Google), ttclid (TikTok).
        client_ip_address (str | Unset):
        client_user_agent (str | Unset):
        country (str | Unset):
        email (str | Unset):
        external_id (str | Unset):
        first_name (str | Unset):
        last_name (str | Unset):
        phone (str | Unset):
        postal_code (str | Unset):
    """

    browser_id: str | Unset = UNSET
    click_id: str | Unset = UNSET
    client_ip_address: str | Unset = UNSET
    client_user_agent: str | Unset = UNSET
    country: str | Unset = UNSET
    email: str | Unset = UNSET
    external_id: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        browser_id = self.browser_id

        click_id = self.click_id

        client_ip_address = self.client_ip_address

        client_user_agent = self.client_user_agent

        country = self.country

        email = self.email

        external_id = self.external_id

        first_name = self.first_name

        last_name = self.last_name

        phone = self.phone

        postal_code = self.postal_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if browser_id is not UNSET:
            field_dict["browser_id"] = browser_id
        if click_id is not UNSET:
            field_dict["click_id"] = click_id
        if client_ip_address is not UNSET:
            field_dict["client_ip_address"] = client_ip_address
        if client_user_agent is not UNSET:
            field_dict["client_user_agent"] = client_user_agent
        if country is not UNSET:
            field_dict["country"] = country
        if email is not UNSET:
            field_dict["email"] = email
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        browser_id = d.pop("browser_id", UNSET)

        click_id = d.pop("click_id", UNSET)

        client_ip_address = d.pop("client_ip_address", UNSET)

        client_user_agent = d.pop("client_user_agent", UNSET)

        country = d.pop("country", UNSET)

        email = d.pop("email", UNSET)

        external_id = d.pop("external_id", UNSET)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        ad_conversion_user_data = cls(
            browser_id=browser_id,
            click_id=click_id,
            client_ip_address=client_ip_address,
            client_user_agent=client_user_agent,
            country=country,
            email=email,
            external_id=external_id,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            postal_code=postal_code,
        )

        ad_conversion_user_data.additional_properties = d
        return ad_conversion_user_data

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
