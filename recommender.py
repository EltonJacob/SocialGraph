"""You'll implement this."""

from typing import List, Optional, Set
from collections import deque
from graph import SocialGraph
from user import User


def shortest_path(graph: SocialGraph, user_a: str, user_b: str) -> Optional[List[str]]:
    """
    Find the shortest friendship path from user_a to user_b using BFS.

    Returns a list of user IDs [user_a, ..., user_b], or None if disconnected.
    Returns [user_a] if user_a == user_b.

    TODO: implement using BFS.
    """
    if user_a == user_b:
        return [user_a]
    queue = deque([user_a])
    came_from = {user_a:None}
    path = []
    while queue:
        user = queue.popleft()
        if user == user_b:
            path = createPath(came_from,user_a,user_b)
            return path
        friends = graph.friends_of(user)
        for uId in friends:
            if uId not in came_from:
                came_from[uId] = user
                queue.append(uId)
    return None

def createPath(came_from, start, end):
    path = []
    current = end
    while current != start:
        path.append(current)
        current = came_from[current]
    path.append(start)
    path.reverse()
    return path

def mutual_friends(graph: SocialGraph, user_a: str, user_b: str) -> Set[str]:
    """
    Return the set of user IDs who are friends with BOTH user_a and user_b.

    TODO: implement.
    """
    if user_a == user_b:
        return graph.friends_of(user_a)
    result = set()
    user_a_friends = graph.friends_of(user_a)
    user_b_friends = graph.friends_of(user_b)

    for uId in user_b_friends:
        if uId in user_a_friends:
            result.add(uId)
    return result


def friend_recommendations(
    graph: SocialGraph,
    user_id: str,
    limit: int = 5,
) -> List[str]:
    """
    Return up to `limit` friend recommendations for the given user.

    Algorithm:
    1. Collect all friends-of-friends (2 hops away)
    2. Exclude: the user themselves and their current friends
    3. Sort by number of mutual friends (descending)
    4. Return top `limit` user IDs

    TODO: implement.
    """
    friends = graph.friends_of(user_id)
    mutual = []
    for u_id in friends:
        for u_id_2 in graph.friends_of(u_id):
            mutual.extend(mutual_friends(graph,u_id,u_id_2))
    return mutual


def communities(graph: SocialGraph) -> List[Set[str]]:
    """
    Return a list of connected components in the friendship graph.
    Each component is a set of user IDs.
    Users with no friends appear as singleton sets.

    TODO: implement using BFS or DFS.
    """
    result = []
    visited:Set[str]=set()

    def bfs(start:str)->Set[str]:
        component = set()
        queue = deque([start])
        while queue:
            uid = queue.popleft()
            if uid in visited:
                continue
            visited.add(uid)
            component.add(uid)
            for neighbor in graph.friends_of(uid):
                if neighbor not in visited:
                    queue.append(neighbor)
        return component
    
    for uid in graph._users.keys():
        if uid not in visited:
            result.append(bfs(uid))

    return result
