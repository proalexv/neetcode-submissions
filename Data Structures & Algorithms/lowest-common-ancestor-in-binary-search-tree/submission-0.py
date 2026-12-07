# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def LCA(root,p,q):
            LCA = root
            # if they diverge
            if (p.val < root.val and q.val  > root.val) or (p.val >root.val and q.val < root.val):
                return LCA
            if (q.val==root.val) or (p.val == root.val):
                return LCA
            if (p.val < root.val and q.val < root.val):
                LCA = root.left
                return self.lowestCommonAncestor(root.left, p, q)
            if (p.val > root.val and q.val > root.val):
                LCA = root.right
                return self.lowestCommonAncestor(root.right, p, q)
        
        return LCA(root,p,q)
            