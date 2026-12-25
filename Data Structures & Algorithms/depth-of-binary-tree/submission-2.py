# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # # Recursion
        # if not root:
        #     return 0

        # left = self.maxDepth(root.left)
        # right = self.maxDepth(root.right)

        # return 1+max(left,right)




        # # Iterative DFS
        # if not root:
        #     return 0

        # maxdepth = 0
        # stack = [(root,1)]
        
        # while stack:
        #     curr, depth = stack.pop()
        #     maxdepth = max(maxdepth, depth)
        #     if curr.right:
        #         stack.append((curr.right, depth+1))
        #     if curr.left:
        #         stack.append((curr.left,depth+1))
        # return maxdepth









        # BFS
        if not root:
            return 0
        
        q = deque([root])
        depth = 0

        while q:
            for i in range(len(q)):
                curr = q.popleft()
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            depth +=1
        return depth

            

                














