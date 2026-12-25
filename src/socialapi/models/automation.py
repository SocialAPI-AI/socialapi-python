from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.automation_status import AutomationStatus
from ..models.automation_trigger import AutomationTrigger
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.automation_sending import AutomationSending
    from ..models.step import Step


T = TypeVar("T", bound="Automation")


@_attrs_define
class Automation:
    """
    Attributes:
        account_id (str):  Example: acc_01HZ9X3Q4R5M6N7P8V2K0W1J.
        created_at (datetime.datetime):
        failed_count (int): Actions that failed
        fired_count (int): Events the Automation ran against
        id (str):  Example: aut_01J9Z8Y7X6W5V4T3S2R1Q0P9N8.
        name (str):  Example: Send the link.
        once_per_person (bool): Reach each person at most once. A run in which nothing was sent and nothing is waiting
            does not count
        sending (AutomationSending):
        sent_count (int): Actions carried out successfully
        skipped_count (int): Actions not sent because of a limit or a change to the automation
        status (AutomationStatus):
        steps (list[Step]): Up to 10 Steps forming a graph. One must have the key "start"
        trigger (AutomationTrigger):
        updated_at (datetime.datetime):
        waiting_count (int): Actions waiting right now. Each will be sent, fail or be skipped later
        post_ids (list[str] | Unset): Up to 100 platform post ids, each 1 to 100 characters, a comment must be on.
            Omitted means every post. Comment trigger only
    """

    account_id: str
    created_at: datetime.datetime
    failed_count: int
    fired_count: int
    id: str
    name: str
    once_per_person: bool
    sending: AutomationSending
    sent_count: int
    skipped_count: int
    status: AutomationStatus
    steps: list[Step]
    trigger: AutomationTrigger
    updated_at: datetime.datetime
    waiting_count: int
    post_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        created_at = self.created_at.isoformat()

        failed_count = self.failed_count

        fired_count = self.fired_count

        id = self.id

        name = self.name

        once_per_person = self.once_per_person

        sending = self.sending.to_dict()

        sent_count = self.sent_count

        skipped_count = self.skipped_count

        status = self.status.value

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        trigger = self.trigger.value

        updated_at = self.updated_at.isoformat()

        waiting_count = self.waiting_count

        post_ids: list[str] | Unset = UNSET
        if not isinstance(self.post_ids, Unset):
            post_ids = self.post_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "created_at": created_at,
                "failed_count": failed_count,
                "fired_count": fired_count,
                "id": id,
                "name": name,
                "once_per_person": once_per_person,
                "sending": sending,
                "sent_count": sent_count,
                "skipped_count": skipped_count,
                "status": status,
                "steps": steps,
                "trigger": trigger,
                "updated_at": updated_at,
                "waiting_count": waiting_count,
            }
        )
        if post_ids is not UNSET:
            field_dict["post_ids"] = post_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automation_sending import AutomationSending  # noqa: PLC0415
        from ..models.step import Step  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        failed_count = d.pop("failed_count")

        fired_count = d.pop("fired_count")

        id = d.pop("id")

        name = d.pop("name")

        once_per_person = d.pop("once_per_person")

        sending = AutomationSending.from_dict(d.pop("sending"))

        sent_count = d.pop("sent_count")

        skipped_count = d.pop("skipped_count")

        status = AutomationStatus(d.pop("status"))

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = Step.from_dict(steps_item_data)

            steps.append(steps_item)

        trigger = AutomationTrigger(d.pop("trigger"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        waiting_count = d.pop("waiting_count")

        post_ids = cast(list[str], d.pop("post_ids", UNSET))

        automation = cls(
            account_id=account_id,
            created_at=created_at,
            failed_count=failed_count,
            fired_count=fired_count,
            id=id,
            name=name,
            once_per_person=once_per_person,
            sending=sending,
            sent_count=sent_count,
            skipped_count=skipped_count,
            status=status,
            steps=steps,
            trigger=trigger,
            updated_at=updated_at,
            waiting_count=waiting_count,
            post_ids=post_ids,
        )

        automation.additional_properties = d
        return automation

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
