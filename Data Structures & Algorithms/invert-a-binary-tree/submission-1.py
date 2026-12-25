# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        ##Recursion DFS

        # if not root:
        #     return None

        # root.left, root.right = root.right, root.left

        # self.invertTree(root.left)
        # self.invertTree(root.right)

        # return root 





        ##Iterative DFS
        # if not root :
        #     return None
        
        # stack = [root]

        # while stack:
        #     curr = stack.pop()
        #     curr.left, curr.right = curr.right, curr.left

        #     if curr.right:
        #         stack.append(curr.right)
        #     if curr.left:
        #         stack.append(curr.left)
        # return root




        ##BFS
        if not root:
            return None

        q = deque([root])

        while q:
            curr = q.popleft()

            curr.left, curr.right = curr.right, curr.left

            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)
        return root


