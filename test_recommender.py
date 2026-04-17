"""Tests for recommender functions. Implement recommender.py to make these pass."""

import unittest
from user import User
from graph import SocialGraph
from recommender import shortest_path, mutual_friends, friend_recommendations, communities


def build_graph():
    g = SocialGraph()
    for uid in ["alice", "bob", "carol", "dave", "eve", "frank", "lonely"]:
        g.add_user(User(uid, uid.capitalize()))
    for a, b in [("alice", "bob"), ("alice", "carol"), ("bob", "dave"),
                 ("carol", "dave"), ("dave", "eve"), ("frank", "eve")]:
        g.add_friendship(a, b)
    return g


class ShortestPathTest(unittest.TestCase):

    def setUp(self):
        self.g = build_graph()

    def test_self_path(self):
        result = shortest_path(self.g, "alice", "alice")
        self.assertEqual(result, ["alice"])

    def test_direct_friends(self):
        result = shortest_path(self.g, "alice", "bob")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], "alice")
        self.assertEqual(result[-1], "bob")

    def test_two_hops(self):
        result = shortest_path(self.g, "alice", "dave")
        self.assertIsNotNone(result)
        self.assertEqual(len(result), 3)

    def test_disconnected(self):
        result = shortest_path(self.g, "alice", "lonely")
        self.assertIsNone(result)

    def test_path_is_connected(self):
        result = shortest_path(self.g, "alice", "frank")
        self.assertIsNotNone(result)
        for i in range(len(result) - 1):
            self.assertTrue(self.g.are_friends(result[i], result[i+1]))


class MutualFriendsTest(unittest.TestCase):

    def setUp(self):
        self.g = build_graph()

    def test_mutual_friends(self):
        mutual = mutual_friends(self.g, "alice", "dave")
        self.assertSetEqual(mutual, {"bob", "carol"})

    def test_no_mutual_friends(self):
        mutual = mutual_friends(self.g, "alice", "frank")
        self.assertEqual(len(mutual), 0)


class RecommendationsTest(unittest.TestCase):

    def setUp(self):
        self.g = build_graph()

    def test_returns_list(self):
        recs = friend_recommendations(self.g, "alice")
        self.assertIsInstance(recs, list)

    def test_excludes_self(self):
        recs = friend_recommendations(self.g, "alice")
        self.assertNotIn("alice", recs)

    def test_excludes_existing_friends(self):
        recs = friend_recommendations(self.g, "alice")
        friends = self.g.friends_of("alice")
        for rec in recs:
            self.assertNotIn(rec, friends)

    def test_respects_limit(self):
        recs = friend_recommendations(self.g, "alice", limit=1)
        self.assertLessEqual(len(recs), 1)


class CommunitiesTest(unittest.TestCase):

    def setUp(self):
        self.g = build_graph()

    def test_returns_list_of_sets(self):
        result = communities(self.g)
        self.assertIsInstance(result, list)
        for comp in result:
            self.assertIsInstance(comp, set)

    def test_all_users_covered(self):
        result = communities(self.g)
        all_ids = set()
        for comp in result:
            all_ids |= comp
        self.assertSetEqual(all_ids, self.g.all_user_ids())

    def test_lonely_user_is_singleton(self):
        result = communities(self.g)
        singletons = [c for c in result if len(c) == 1]
        singleton_ids = {next(iter(s)) for s in singletons}
        self.assertIn("lonely", singleton_ids)

    def test_connected_component_count(self):
        # alice-bob-carol-dave-eve-frank are connected; lonely is separate
        result = communities(self.g)
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
