import unittest

from algs.easy.symmetric_tree import Solution
from algs.tree_node import TreeNode


class TestSymmetricTree(unittest.TestCase):
    def test_mirrored_subtrees(self):
        root = TreeNode(
            1,
            left=TreeNode(2, left=TreeNode(3), right=TreeNode(4)),
            right=TreeNode(2, left=TreeNode(4), right=TreeNode(3)),
        )

        self.assertTrue(Solution().isSymmetric(root))

    def test_both_subtrees_have_only_a_right_child(self):
        root = TreeNode(
            1,
            left=TreeNode(2, right=TreeNode(3)),
            right=TreeNode(2, right=TreeNode(3)),
        )

        self.assertFalse(Solution().isSymmetric(root))


if __name__ == "__main__":
    unittest.main()
