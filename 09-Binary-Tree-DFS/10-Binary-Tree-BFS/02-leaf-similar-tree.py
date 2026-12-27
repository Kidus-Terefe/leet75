class Solution:
    def leafSimilar(self, root1: Optional[TreeNode],
                    root2: Optional[TreeNode]) -> bool:

        def getLeaves(root, leaves):
            if not root:
                return

            if not root.left and not root.right:
                leaves.append(root.val)
                return

            getLeaves(root.left, leaves)
            getLeaves(root.right, leaves)

        leaves1 = []
        leaves2 = []

        getLeaves(root1, leaves1)
        getLeaves(root2, leaves2)

        return leaves1 == leaves2