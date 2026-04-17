"""Tests for SocialGraph (should pass as-is)."""

import unittest
from user import User
from graph import SocialGraph


class GraphTest(unittest.TestCase):

    def setUp(self):
        self.g = SocialGraph()
        for uid in ["alice", "bob", "carol"]:
            self.g.add_user(User(uid, uid.capitalize()))

    def test_add_user(self):
        self.assertIn("alice", self.g.all_user_ids())

    def test_add_friendship(self):
        self.g.add_friendship("alice", "bob")
        self.assertTrue(self.g.are_friends("alice", "bob"))
        self.assertTrue(self.g.are_friends("bob", "alice"))  # symmetric

    def test_remove_friendship(self):
        self.g.add_friendship("alice", "bob")
        self.g.remove_friendship("alice", "bob")
        self.assertFalse(self.g.are_friends("alice", "bob"))

    def test_friends_of(self):
        self.g.add_friendship("alice", "bob")
        self.g.add_friendship("alice", "carol")
        friends = self.g.friends_of("alice")
        self.assertSetEqual(friends, {"bob", "carol"})

    def test_self_friend_raises(self):
        with self.assertRaises(ValueError):
            self.g.add_friendship("alice", "alice")

    def test_friendship_count(self):
        self.g.add_friendship("alice", "bob")
        self.g.add_friendship("bob", "carol")
        self.assertEqual(self.g.friendship_count(), 2)


if __name__ == "__main__":
    unittest.main()
