from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class BotUser:
    """Сам бот, как его показывает getMe."""

    id: int
    is_bot: bool
    first_name: str
    can_join_groups: bool
    can_read_all_group_messages: bool
    can_take_calls: bool
    supports_inline_queries: bool
    can_connect_to_business: bool = False
    has_topics_enabled: bool = False
    allows_users_to_create_topics: bool = False
    has_topic_sidebar: bool = False
    can_manage_bots: bool = False
    supports_join_request_queries: bool = False
    supports_guest_queries: bool = False
    needs_inline_query_location: bool = False
    has_main_web_app: bool = False
    pages_granted: bool = False
    pages_key: str | None = None
    last_name: str | None = None
    username: str | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "BotUser":
        return cls(
            id=d["id"],
            is_bot=d["is_bot"],
            first_name=d["first_name"],
            can_join_groups=d.get("can_join_groups", True),
            can_read_all_group_messages=d.get("can_read_all_group_messages", False),
            can_take_calls=d.get("can_take_calls", False),
            supports_inline_queries=d.get("supports_inline_queries", False),
            can_connect_to_business=d.get("can_connect_to_business", False),
            has_topics_enabled=d.get("has_topics_enabled", False),
            allows_users_to_create_topics=d.get("allows_users_to_create_topics", False),
            has_topic_sidebar=d.get("has_topic_sidebar", False),
            can_manage_bots=d.get("can_manage_bots", False),
            supports_join_request_queries=d.get("supports_join_request_queries", False),
            supports_guest_queries=d.get("supports_guest_queries", False),
            needs_inline_query_location=d.get("needs_inline_query_location", False),
            has_main_web_app=d.get("has_main_web_app", False),
            pages_granted=d.get("pages_granted", False),
            pages_key=d.get("pages_key"),
            last_name=d.get("last_name"),
            username=d.get("username"),
            raw=d,
        ) 