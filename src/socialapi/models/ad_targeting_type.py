from enum import StrEnum


class AdTargetingType(StrEnum):
    AD_TARGETING_BEHAVIOR = "behavior"
    AD_TARGETING_DEMOGRAPHIC = "demographic"
    AD_TARGETING_INTEREST = "interest"
    AD_TARGETING_KEYWORD = "keyword"
    AD_TARGETING_LOCATION = "location"
    AD_TARGETING_TOPIC = "topic"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "AdTargetingType | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
