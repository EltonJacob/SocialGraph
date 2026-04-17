"""SocialGraph — complete and working."""

from typing import Set, Dict, Optional
from user import User


class SocialGraph:
    """
    An undirected friendship graph.
    Friendships are symmetric: if A friends B, then B friends A.
    """

    def __init__(self):
        self._users: Dict[str, User] = {}
        self._adj: Dict[str, Set[str]] = {}  # user_id -> set of friend user_ids

    def add_user(self, user: User) -> None:
        if user.user_id not in self._users:
            self._users[user.user_id] = user
            self._adj[user.user_id] = set()

    def add_friendship(self, user_id_a: str, user_id_b: str) -> None:
        """Add a symmetric friendship between two users."""
        if user_id_a not in self._adj or user_id_b not in self._adj:
            raise ValueError(f"Both users must be added first")
        if user_id_a == user_id_b:
            raise ValueError("Cannot friend yourself")
        self._adj[user_id_a].add(user_id_b)
        self._adj[user_id_b].add(user_id_a)

    def remove_friendship(self, user_id_a: str, user_id_b: str) -> None:
        self._adj[user_id_a].discard(user_id_b)
        self._adj[user_id_b].discard(user_id_a)

    def friends_of(self, user_id: str) -> Set[str]:
        """Return all friend IDs for a user."""
        return set(self._adj.get(user_id, set()))

    def are_friends(self, user_id_a: str, user_id_b: str) -> bool:
        return user_id_b in self._adj.get(user_id_a, set())

    def get_user(self, user_id: str) -> Optional[User]:
        return self._users.get(user_id)

    def all_user_ids(self) -> Set[str]:
        return set(self._users.keys())

    def user_count(self) -> int:
        return len(self._users)

    def friendship_count(self) -> int:
        return sum(len(friends) for friends in self._adj.values()) // 2
