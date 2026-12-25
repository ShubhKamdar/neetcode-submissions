# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        difference = 0
        def diff(root):
            nonlocal difference
            if not root:
                return 0
            
            left = diff(root.left)
            right = diff(root.right)
            difference = max(difference, abs(left -right))

            return 1 + max(left,right)
        
        diff(root)
        if difference >1:
            return False
        
        return True