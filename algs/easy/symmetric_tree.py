from algs.tree_node import TreeNode

# LeetCode 101: Symmetric Tree
# https://leetcode.com/problems/symmetric-tree/description/
# Task: Determine whether a nonempty binary tree is symmetric around its root.
# Mirrored nodes must have equal values, and the left and right subtrees must
# have matching structure when their child directions are reversed.
class Solution:
    # Time Complexity: O(n), comparing mirrored node pairs at most once.
    # Space Complexity: O(h), for the recursive stack; O(n) in the worst case.
    # n = number of nodes; h = tree height.
    def isSymmetric(self, root: TreeNode | None) -> bool:
        return not self.notSymmetric(root.left, root.right)

    def notSymmetric(self, left: TreeNode | None, right: TreeNode | None) -> bool:
        if left is None or right is None:
            return False
        elif left is None:
            return True
        elif right is None:
            return True
        elif left.val != right.val:
            return True
        not_symmetric = False

        if left.left is not None and right.right is not None:
            not_symmetric = self.notSymmetric(left.left, right.right)
        elif left.left is None and right.right is not None:
            not_symmetric = True
        elif left.left is not None:
            not_symmetric = True

        if not_symmetric:
            return not_symmetric

        if left.right is not None and right.left is not None:
            not_symmetric = self.notSymmetric(left.right, right.left)
        elif left.right is None and right.left is not None:
            not_symmetric = True
        elif left.right is not None:
            not_symmetric = True

        return not_symmetric
