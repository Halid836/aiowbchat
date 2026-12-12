from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class ChatAdministratorRights:
    """
    Права администратора, о которых бот просит при назначении.
    """
    is_anonymous: bool = False
    can_manage_chat: bool = True
    can_change_info: bool = False
    can_post_messages: bool = False
    can_edit_messages: bool = False
    can_delete_messages: bool = False
    can_restrict_members: bool = False
    can_invite_users: bool = False
    can_pin_messages: bool = False
    can_promote_members: bool = False
    can_manage_topics: bool = False
    can_manage_video_chats: bool = False
    can_post_stories: bool = False
    can_edit_stories: bool = False
    can_delete_stories: bool = False

    def to_dict(self) -> dict:
        return {
            "is_anonymous": self.is_anonymous,
            "can_manage_chat": self.can_manage_chat,
            "can_change_info": self.can_change_info,
            "can_post_messages": self.can_post_messages,
            "can_edit_messages": self.can_edit_messages,
            "can_delete_messages": self.can_delete_messages,
            "can_restrict_members": self.can_restrict_members,
            "can_invite_users": self.can_invite_users,
            "can_pin_messages": self.can_pin_messages,
            "can_promote_members": self.can_promote_members,
            "can_manage_topics": self.can_manage_topics,
            "can_manage_video_chats": self.can_manage_video_chats,
            "can_post_stories": self.can_post_stories,
            "can_edit_stories": self.can_edit_stories,
            "can_delete_stories": self.can_delete_stories,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "ChatAdministratorRights":
        return cls(
            is_anonymous=d.get("is_anonymous", False),
            can_manage_chat=d.get("can_manage_chat", True),
            can_change_info=d.get("can_change_info", False),
            can_post_messages=d.get("can_post_messages", False),
            can_edit_messages=d.get("can_edit_messages", False),
            can_delete_messages=d.get("can_delete_messages", False),
            can_restrict_members=d.get("can_restrict_members", False),
            can_invite_users=d.get("can_invite_users", False),
            can_pin_messages=d.get("can_pin_messages", False),
            can_promote_members=d.get("can_promote_members", False),
            can_manage_topics=d.get("can_manage_topics", False),
            can_manage_video_chats=d.get("can_manage_video_chats", False),
            can_post_stories=d.get("can_post_stories", False),
            can_edit_stories=d.get("can_edit_stories", False),
            can_delete_stories=d.get("can_delete_stories", False),
        ) 