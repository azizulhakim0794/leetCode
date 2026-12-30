# python3 100_Same_Tree.py


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:

        # Base case
        if p is None and q is None:
            return True

        if p is None or q is None:
            return False

        if p.val != q.val:
            return False

        return (
            self.isSameTree(p.left, q.left)
            and
            self.isSameTree(p.right, q.right)
        )


def print_tree(root):
    if root is None:
        return

    print(root.val, end=" ")
    print_tree(root.left)
    print_tree(root.right)


# Create first tree
p = TreeNode(
    4,
    TreeNode(2, TreeNode(1), TreeNode(3)),
    TreeNode(7, TreeNode(6), TreeNode(9))
)

# Create second tree
q = TreeNode(
    4,
    TreeNode(2, TreeNode(1), TreeNode(3)),
    TreeNode(7, TreeNode(6), TreeNode(9))
)

solution = Solution()

print("Tree P:")
print_tree(p)

print("\nTree Q:")
print_tree(q)

result = solution.isSameTree(p, q)

print("\nAre both trees identical?")
print(result)