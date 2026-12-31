"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        OldToNew = {}

        def dfs(node):
            if node in OldToNew:
                return OldToNew[node]
            
            copy = Node(node.val)
            OldToNew[node] = copy

            for i in node.neighbors:
                copy.neighbors.append(dfs(i))
            
            return copy
        if not node:
            return None
        return dfs(node)