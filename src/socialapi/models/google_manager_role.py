from enum import StrEnum


class GoogleManagerRole(StrEnum):
    GOOGLE_MANAGER_ROLE_MANAGER = "MANAGER"
    GOOGLE_MANAGER_ROLE_OWNER = "OWNER"
    GOOGLE_MANAGER_ROLE_PRIMARY_OWNER = "PRIMARY_OWNER"
    GOOGLE_MANAGER_ROLE_SITE_MANAGER = "SITE_MANAGER"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "GoogleManagerRole | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
