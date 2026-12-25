# python3 104_Maximum_Depth_of_Binary_Tree.py

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


root = TreeNode(20)
root.left = TreeNode(10)
root.right = TreeNode(30)
root.right.left = TreeNode(35)
root.right.right = TreeNode(35)

root.left.left = TreeNode(5)
root.left.right = TreeNode(15)

def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)