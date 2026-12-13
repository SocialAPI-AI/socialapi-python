from enum import StrEnum


class AdObjectType(StrEnum):
    AD_OBJECT_ACCOUNT = "account"
    AD_OBJECT_AD = "ad"
    AD_OBJECT_AD_SET = "ad_set"
    AD_OBJECT_CAMPAIGN = "campaign"
    AD_OBJECT_CREATIVE = "creative"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "AdObjectType | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
