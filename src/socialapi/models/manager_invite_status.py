from enum import StrEnum


class ManagerInviteStatus(StrEnum):
    MANAGER_INVITE_ACCEPTED = "accepted"
    MANAGER_INVITE_ALREADY_INVITED = "already_invited"
    MANAGER_INVITE_FAILED = "failed"
    MANAGER_INVITE_INVITED = "invited"
    MANAGER_INVITE_OWNER_REQUIRED = "owner_required"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "ManagerInviteStatus | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
