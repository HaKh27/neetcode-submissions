# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_idx={val:i for i,val in enumerate(inorder)}
        preorder_val= iter(preorder)

        def helper(left,right):
            if left>right: 
                return None 
            
            root= TreeNode(next(preorder_val))
            root_index= inorder_idx[root.val]
        
            root.left= helper(left, root_index-1)
            root.right= helper(root_index+1, right)
            return root

        return helper(0, len(inorder)-1)













        