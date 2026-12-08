# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def DFS(root, minn, maxx):
            #Base case, hitting the end results in true
            if not root: 
                return True
            #if a node does not follow the BST property of satisying it's value between it's allowed range, return false. 
            if not (minn < root.val < maxx):
                return False

            # Recursvily call DFS on left and right subtree. 
            return DFS(root.left, minn, root.val) and DFS(root.right, root.val, maxx)
        
        return DFS(root, float("-inf"), float("inf"))