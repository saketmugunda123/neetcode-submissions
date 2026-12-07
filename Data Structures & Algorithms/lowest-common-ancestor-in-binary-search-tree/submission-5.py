# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        def dfs(root,p,q):
            
            #base cases
            if not root:
                return None
            if root.val == p.val:
                return root
            if root.val == q.val:
                return root
            
            left = dfs(root.left,p,q)
            right = dfs(root.right,p,q)

            #if left and not right, that means you have only found 1 value so you 
            #pass it up. if both return root (thats the answer)

            if left and right:
                return root
            if left:
                return left
            if right:
                return right
        return dfs(root,p,q)
            

            
        