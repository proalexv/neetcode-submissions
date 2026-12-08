# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        self.good_nodes = 0 
        
        def DFS (root, max_value ):
            if not root: 
                return 
            
            if root.val >= max_value: 
                 self.good_nodes += 1
            
            max_value = max(max_value, root.val)
           
            DFS(root.left, max_value)
            
            DFS(root.right, max_value)
        
        DFS(root, root.val)
        return self.good_nodes

        # Time o(n) where n = nodes 
        # Space O(h) where h = height of the tree 