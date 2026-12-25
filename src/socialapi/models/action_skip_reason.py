from enum import StrEnum


class ActionSkipReason(StrEnum):
    ACTION_SKIP_REASON_ACCOUNT_HELD = "account_held"
    ACTION_SKIP_REASON_ALREADY_REPLIED = "already_replied"
    ACTION_SKIP_REASON_AUTOMATION_CHANGED = "automation_changed"
    ACTION_SKIP_REASON_EXPIRED = "expired"
    ACTION_SKIP_REASON_RATE_LIMIT = "rate_limit"
    ACTION_SKIP_REASON_REPEATED_TEXT = "repeated_text"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "ActionSkipReason | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
