from __future__ import annotations

from dataclasses import dataclass, field

from .chat_photo import ChatPhoto
from .accepted_gift_types import AcceptedGiftTypes


@dataclass
class Chat:
    """Чат. Поля после title приходят из getChat."""

    id: int
    type: str
    title: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    description: str | None = None
    permissions: dict | None = None
    guard_bot: "User | None" = None
    invite_link: str | None = None
    accent_color_id: int | None = None
    max_reaction_count: int | None = None
    accepted_gift_types: AcceptedGiftTypes | None = None
    is_forum: bool | None = None
    photo: ChatPhoto | None = None
    pinned_message: dict | None = None
    linked_chat_id: int | None = None
    slow_mode_delay: int | None = None
    join_by_request: bool | None = None
    join_to_send_messages: bool | None = None
    message_auto_delete_time: int | None = None
    has_protected_content: bool | None = None
    has_hidden_members: bool | None = None
    has_visible_history: bool | None = None
    sign_messages: bool | None = None
    available_reactions: list[dict] | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "Chat":
        from .user import User

        return cls(
            id=d["id"],
            type=d["type"],
            title=d.get("title"),
            first_name=d.get("first_name"),
            last_name=d.get("last_name"),
            username=d.get("username"),
            description=d.get("description"),
            permissions=d.get("permissions"),
            guard_bot=User.from_dict(d["guard_bot"]) if d.get("guard_bot") else None,
            invite_link=d.get("invite_link"),
            accent_color_id=d.get("accent_color_id"),
            max_reaction_count=d.get("max_reaction_count"),
            accepted_gift_types=(
                AcceptedGiftTypes.from_dict(d["accepted_gift_types"])
                if d.get("accepted_gift_types") else None
            ),
            is_forum=d.get("is_forum"),
            photo=ChatPhoto.from_dict(d["photo"]) if d.get("photo") else None,
            pinned_message=d.get("pinned_message"),
            linked_chat_id=d.get("linked_chat_id"),
            slow_mode_delay=d.get("slow_mode_delay"),
            join_by_request=d.get("join_by_request"),
            join_to_send_messages=d.get("join_to_send_messages"),
            message_auto_delete_time=d.get("message_auto_delete_time"),
            has_protected_content=d.get("has_protected_content"),
            has_hidden_members=d.get("has_hidden_members"),
            has_visible_history=d.get("has_visible_history"),
            sign_messages=d.get("sign_messages"),
            available_reactions=d.get("available_reactions"),
            raw=d,
        ) 