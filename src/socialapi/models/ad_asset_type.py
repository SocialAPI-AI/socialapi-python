from enum import StrEnum


class AdAssetType(StrEnum):
    AD_ASSET_BUSINESS = "business"
    AD_ASSET_CONVERSION_ACTION = "conversion_action"
    AD_ASSET_DATASET = "dataset"
    AD_ASSET_IDENTITY = "identity"
    AD_ASSET_INSTAGRAM_ACCOUNT = "instagram_account"
    AD_ASSET_PAGE = "page"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "AdAssetType | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
