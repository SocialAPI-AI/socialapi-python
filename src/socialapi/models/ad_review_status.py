from enum import StrEnum


class AdReviewStatus(StrEnum):
    AD_REVIEW_APPROVED = "approved"
    AD_REVIEW_LIMITED = "limited"
    AD_REVIEW_PENDING = "pending"
    AD_REVIEW_REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "AdReviewStatus | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
