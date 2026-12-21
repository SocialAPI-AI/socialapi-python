from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.comment_attachment_input import CommentAttachmentInput


T = TypeVar("T", bound="ReplyCommentRequest")


@_attrs_define
class ReplyCommentRequest:
    """
    Attributes:
        account_id (str):  Example: acc_01HZ9X3Q4R5M6N7P8V2K0W1J.
        attachment (CommentAttachmentInput | Unset):
        comment_id (str | Unset): CommentID is the comment to reply to. Leave it out to comment on the post itself.
            Example: 17858893269577012.
        text (str | Unset): Text is required unless an attachment is sent. Example: Thank you!.
    """

    account_id: str
    attachment: CommentAttachmentInput | Unset = UNSET
    comment_id: str | Unset = UNSET
    text: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        comment_id = self.comment_id

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
            }
        )
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if comment_id is not UNSET:
            field_dict["comment_id"] = comment_id
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.comment_attachment_input import CommentAttachmentInput  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id")

        _attachment = d.pop("attachment", UNSET)
        attachment: CommentAttachmentInput | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = CommentAttachmentInput.from_dict(_attachment)

        comment_id = d.pop("comment_id", UNSET)

        text = d.pop("text", UNSET)

        reply_comment_request = cls(
            account_id=account_id,
            attachment=attachment,
            comment_id=comment_id,
            text=text,
        )

        reply_comment_request.additional_properties = d
        return reply_comment_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
