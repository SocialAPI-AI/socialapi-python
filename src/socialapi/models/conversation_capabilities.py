from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dm_text_format import DMTextFormat

if TYPE_CHECKING:
    from ..models.attachment_capability import AttachmentCapability


T = TypeVar("T", bound="ConversationCapabilities")


@_attrs_define
class ConversationCapabilities:
    """
    Attributes:
        attachments (list[AttachmentCapability]): Attachments is empty when the platform takes no attachments. A type
            can appear more than once, with a different size limit per MIME type.
        mark_seen (bool): MarkSeen is true when the mark_seen sender action is available.
        max_attachments (int): MaxAttachments is how many attachments one send can carry. Each is delivered as its own
            message. Example: 10.
        max_text_length (int): MaxTextLength is 0 when the platform encrypts the conversation, so it cannot be answered
            here. Example: 1000.
        reaction_emojis (list[str] | None): ReactionEmojis lists the only emojis the platform accepts as a reaction.
            Null when any single emoji works.
        reactions (bool):
        reply_to (bool): ReplyTo is true when a message can quote an earlier one with reply_to_message_id.
        text_formats (list[DMTextFormat]): TextFormats lists the values text_format accepts. Example: ['plain'].
        typing (bool): Typing is true when the typing_on sender action is available.
        typing_marks_seen (bool): TypingMarksSeen is true when showing the typing indicator also marks the contact's
            messages as seen.
        unsend (bool): Unsend is true when a message you sent can be deleted for both sides.
        unsend_window_seconds (int | None): UnsendWindowSeconds is how many seconds after sending a message can still be
            unsent. Null when the platform sets no limit, or when unsend is false. Example: 172800.
        voice (bool): Voice is true when an audio attachment can be sent as a voice note.
    """

    attachments: list[AttachmentCapability]
    mark_seen: bool
    max_attachments: int
    max_text_length: int
    reaction_emojis: list[str] | None
    reactions: bool
    reply_to: bool
    text_formats: list[DMTextFormat]
    typing: bool
    typing_marks_seen: bool
    unsend: bool
    unsend_window_seconds: int | None
    voice: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        mark_seen = self.mark_seen

        max_attachments = self.max_attachments

        max_text_length = self.max_text_length

        reaction_emojis: list[str] | None
        if isinstance(self.reaction_emojis, list):
            reaction_emojis = self.reaction_emojis

        else:
            reaction_emojis = self.reaction_emojis

        reactions = self.reactions

        reply_to = self.reply_to

        text_formats = []
        for text_formats_item_data in self.text_formats:
            text_formats_item = text_formats_item_data.value
            text_formats.append(text_formats_item)

        typing = self.typing

        typing_marks_seen = self.typing_marks_seen

        unsend = self.unsend

        unsend_window_seconds: int | None
        unsend_window_seconds = self.unsend_window_seconds

        voice = self.voice

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attachments": attachments,
                "mark_seen": mark_seen,
                "max_attachments": max_attachments,
                "max_text_length": max_text_length,
                "reaction_emojis": reaction_emojis,
                "reactions": reactions,
                "reply_to": reply_to,
                "text_formats": text_formats,
                "typing": typing,
                "typing_marks_seen": typing_marks_seen,
                "unsend": unsend,
                "unsend_window_seconds": unsend_window_seconds,
                "voice": voice,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attachment_capability import AttachmentCapability  # noqa: PLC0415

        d = dict(src_dict)
        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = AttachmentCapability.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        mark_seen = d.pop("mark_seen")

        max_attachments = d.pop("max_attachments")

        max_text_length = d.pop("max_text_length")

        def _parse_reaction_emojis(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reaction_emojis_type_0 = cast(list[str], data)

                return reaction_emojis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        reaction_emojis = _parse_reaction_emojis(d.pop("reaction_emojis"))

        reactions = d.pop("reactions")

        reply_to = d.pop("reply_to")

        text_formats = []
        _text_formats = d.pop("text_formats")
        for text_formats_item_data in _text_formats:
            text_formats_item = DMTextFormat(text_formats_item_data)

            text_formats.append(text_formats_item)

        typing = d.pop("typing")

        typing_marks_seen = d.pop("typing_marks_seen")

        unsend = d.pop("unsend")

        def _parse_unsend_window_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        unsend_window_seconds = _parse_unsend_window_seconds(d.pop("unsend_window_seconds"))

        voice = d.pop("voice")

        conversation_capabilities = cls(
            attachments=attachments,
            mark_seen=mark_seen,
            max_attachments=max_attachments,
            max_text_length=max_text_length,
            reaction_emojis=reaction_emojis,
            reactions=reactions,
            reply_to=reply_to,
            text_formats=text_formats,
            typing=typing,
            typing_marks_seen=typing_marks_seen,
            unsend=unsend,
            unsend_window_seconds=unsend_window_seconds,
            voice=voice,
        )

        conversation_capabilities.additional_properties = d
        return conversation_capabilities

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
