from enum import StrEnum


class TwitterArticleBlockType(StrEnum):
    ARTICLE_ATOMIC = "atomic"
    ARTICLE_BLOCKQUOTE = "blockquote"
    ARTICLE_HEADER_ONE = "header-one"
    ARTICLE_HEADER_TWO = "header-two"
    ARTICLE_ORDERED_ITEM = "ordered-list-item"
    ARTICLE_PARAGRAPH = "unstyled"
    ARTICLE_UNORDERED_ITEM = "unordered-list-item"

    def __str__(self) -> str:
        return str(self.value)

    # Override (templates/str_enum.py.jinja): a value added to the API after this
    # SDK was released decodes as a pseudo-member instead of raising.
    @classmethod
    def _missing_(cls, value: object) -> "TwitterArticleBlockType | None":
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
