class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        stack = [(root, 0, 0)]
        longest = 0

        while stack:
            node, left, right = stack.pop()

            if node:
                longest = max(longest, left, right)

                stack.append((node.left, right + 1, 0))
                stack.append((node.right, 0, left + 1))

        return longest