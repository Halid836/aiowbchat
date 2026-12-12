from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ChatMember:
    status: str
    user: "User"
    is_anonymous: bool | None = None
    custom_title: str | None = None
    can_be_edited: bool | None = None
    can_manage_chat: bool | None = None
    can_post_messages: bool | None = None
    can_edit_messages: bool | None = None
    can_delete_messages: bool | None = None
    can_restrict_members: bool | None = None
    can_promote_members: bool | None = None
    can_manage_video_chats: bool | None = None
    can_post_stories: bool | None = None
    can_edit_stories: bool | None = None
    can_delete_stories: bool | None = None
    can_send_welcome_messages: bool | None = None
    is_member: bool | None = None
    until_date: int | None = None
    can_send_messages: bool | None = None
    can_send_audios: bool | None = None
    can_send_documents: bool | None = None
    can_send_photos: bool | None = None
    can_send_videos: bool | None = None
    can_send_video_notes: bool | None = None
    can_send_voice_notes: bool | None = None
    can_send_polls: bool | None = None
    can_send_other_messages: bool | None = None
    can_add_web_page_previews: bool | None = None
    can_change_info: bool | None = None
    can_invite_users: bool | None = None
    can_pin_messages: bool | None = None
    can_manage_topics: bool | None = None
    can_react_to_messages: bool | None = None
    can_edit_tag: bool | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "ChatMember":
        from .user import User

        return cls(
            status=d["status"],
            user=User.from_dict(d["user"]),
            is_anonymous=d.get("is_anonymous"),
            custom_title=d.get("custom_title"),
            can_be_edited=d.get("can_be_edited"),
            can_manage_chat=d.get("can_manage_chat"),
            can_post_messages=d.get("can_post_messages"),
            can_edit_messages=d.get("can_edit_messages"),
            can_delete_messages=d.get("can_delete_messages"),
            can_restrict_members=d.get("can_restrict_members"),
            can_promote_members=d.get("can_promote_members"),
            can_manage_video_chats=d.get("can_manage_video_chats"),
            can_post_stories=d.get("can_post_stories"),
            can_edit_stories=d.get("can_edit_stories"),
            can_delete_stories=d.get("can_delete_stories"),
            can_send_welcome_messages=d.get("can_send_welcome_messages"),
            is_member=d.get("is_member"),
            until_date=d.get("until_date"),
            can_send_messages=d.get("can_send_messages"),
            can_send_audios=d.get("can_send_audios"),
            can_send_documents=d.get("can_send_documents"),
            can_send_photos=d.get("can_send_photos"),
            can_send_videos=d.get("can_send_videos"),
            can_send_video_notes=d.get("can_send_video_notes"),
            can_send_voice_notes=d.get("can_send_voice_notes"),
            can_send_polls=d.get("can_send_polls"),
            can_send_other_messages=d.get("can_send_other_messages"),
            can_add_web_page_previews=d.get("can_add_web_page_previews"),
            can_change_info=d.get("can_change_info"),
            can_invite_users=d.get("can_invite_users"),
            can_pin_messages=d.get("can_pin_messages"),
            can_manage_topics=d.get("can_manage_topics"),
            can_react_to_messages=d.get("can_react_to_messages"),
            can_edit_tag=d.get("can_edit_tag"),
            raw=d,
        ) 