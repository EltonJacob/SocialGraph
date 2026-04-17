"""Demo runner for the Social Graph."""

from user import User
from graph import SocialGraph
from recommender import shortest_path, mutual_friends, friend_recommendations, communities


def build_sample_graph() -> SocialGraph:
    g = SocialGraph()
    users = [User(uid, uid.capitalize()) for uid in ["alice", "bob", "carol", "dave", "eve", "frank"]]
    for u in users:
        g.add_user(u)

    friendships = [
        ("alice", "bob"), ("alice", "carol"), ("bob", "dave"),
        ("carol", "dave"), ("dave", "eve"), ("frank", "eve"),
    ]
    for a, b in friendships:
        g.add_friendship(a, b)
    return g


def main():
    print("=== Social Graph Demo ===\n")
    g = build_sample_graph()
    print(f"Users: {g.user_count()}, Friendships: {g.friendship_count()}\n")

    path = shortest_path(g, "alice", "frank")
    print(f"Shortest path alice → frank: {path}")

    mutual = mutual_friends(g, "alice", "dave")
    print(f"Mutual friends (alice, dave): {mutual}")

    recs = friend_recommendations(g, "alice", limit=3)
    print(f"Recommendations for alice: {recs}")

    comps = communities(g)
    print(f"Communities: {comps}")


if __name__ == "__main__":
    main()
