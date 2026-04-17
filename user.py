"""User dataclass."""

from dataclasses import dataclass, field


@dataclass
class User:
    user_id: str
    name: str
    interests: list = field(default_factory=list)

    def __hash__(self):
        return hash(self.user_id)

    def __eq__(self, other):
        return isinstance(other, User) and self.user_id == other.user_id
