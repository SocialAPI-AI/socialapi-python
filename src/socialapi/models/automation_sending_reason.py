from enum import StrEnum


class AutomationSendingReason(StrEnum):
    AUTOMATION_SENDING_REASON_MESSAGING_RESTRICTED = "messaging_restricted"
    AUTOMATION_SENDING_REASON_PLATFORM_BLOCK = "platform_block"
    AUTOMATION_SENDING_REASON_PLATFORM_LIMIT = "platform_limit"
    AUTOMATION_SENDING_REASON_RECENT_BLOCK = "recent_block"
    AUTOMATION_SENDING_REASON_VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "AutomationSendingReason | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
