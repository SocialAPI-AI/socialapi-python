from enum import StrEnum


class ListTiktokSoundsDateRange(StrEnum):
    VALUE_0 = "1DAY"
    VALUE_1 = "7DAY"
    VALUE_2 = "30DAY"
    VALUE_3 = "90DAY"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "ListTiktokSoundsDateRange | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
