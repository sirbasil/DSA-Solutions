"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""


# CORRECT VERSION

from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        h = {}

        def dfs(start):
            if start is None:
                return None

            if start in h:
                return h[start]

            clone = Node(start.val)
            h[start] = clone

            for i in start.neighbors:
                clone.neighbors.append(dfs(i))

            return clone

        return dfs(node)
