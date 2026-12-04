# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # precompute all inorder indices — O(1) lookup instead of O(n) scan
        inorder_index = {val: idx for idx, val in enumerate(inorder)}

        def helper(pre_left, pre_right, in_left, in_right):
            if pre_left > pre_right:
                return None
            # root is always first element of current preorder range
            root_val = preorder[pre_left]
            root = TreeNode(root_val)
            # find root in inorder — O(1) with hashmap
            mid = inorder_index[root_val]
            # number of nodes in left subtree
            left_size = mid - in_left
            # recurse with index ranges — no slicing, no copies
            root.left  = helper(pre_left + 1,pre_left + left_size,in_left,mid - 1)
            root.right = helper(pre_left + left_size + 1,pre_right,mid + 1,in_right)
            return root

        return helper(0, len(preorder) - 1, 0, len(inorder) - 1)