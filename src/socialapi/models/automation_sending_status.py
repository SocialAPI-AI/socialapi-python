from enum import StrEnum


class AutomationSendingStatus(StrEnum):
    AUTOMATION_SENDING_STATUS_HELD = "held"
    AUTOMATION_SENDING_STATUS_NORMAL = "normal"
    AUTOMATION_SENDING_STATUS_SLOWED = "slowed"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "AutomationSendingStatus | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
