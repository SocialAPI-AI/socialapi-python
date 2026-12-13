from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ad_lead_form_question import AdLeadFormQuestion
    from ..models.ad_lead_form_raw import AdLeadFormRaw


T = TypeVar("T", bound="AdLeadForm")


@_attrs_define
class AdLeadForm:
    """
    Attributes:
        id (str):  Example: 1234567890.
        name (str):  Example: Spring quote.
        created_at (datetime.datetime | Unset):
        platform_status (str | Unset):  Example: ACTIVE.
        questions (list[AdLeadFormQuestion] | Unset):
        raw (AdLeadFormRaw | Unset):
    """

    id: str
    name: str
    created_at: datetime.datetime | Unset = UNSET
    platform_status: str | Unset = UNSET
    questions: list[AdLeadFormQuestion] | Unset = UNSET
    raw: AdLeadFormRaw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        platform_status = self.platform_status

        questions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.questions, Unset):
            questions = []
            for questions_item_data in self.questions:
                questions_item = questions_item_data.to_dict()
                questions.append(questions_item)

        raw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if platform_status is not UNSET:
            field_dict["platform_status"] = platform_status
        if questions is not UNSET:
            field_dict["questions"] = questions
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ad_lead_form_question import AdLeadFormQuestion  # noqa: PLC0415
        from ..models.ad_lead_form_raw import AdLeadFormRaw  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        platform_status = d.pop("platform_status", UNSET)

        _questions = d.pop("questions", UNSET)
        questions: list[AdLeadFormQuestion] | Unset = UNSET
        if _questions is not UNSET:
            questions = []
            for questions_item_data in _questions:
                questions_item = AdLeadFormQuestion.from_dict(questions_item_data)

                questions.append(questions_item)

        _raw = d.pop("raw", UNSET)
        raw: AdLeadFormRaw | Unset
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = AdLeadFormRaw.from_dict(_raw)

        ad_lead_form = cls(
            id=id,
            name=name,
            created_at=created_at,
            platform_status=platform_status,
            questions=questions,
            raw=raw,
        )

        ad_lead_form.additional_properties = d
        return ad_lead_form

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
