class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        prefix = {0: 1}

        def dfs(node, current):
            if not node:
                return 0

            current += node.val
            count = prefix.get(current - targetSum, 0)

            prefix[current] = prefix.get(current, 0) + 1

            count += dfs(node.left, current)
            count += dfs(node.right, current)

            prefix[current] -= 1

            return count

        return dfs(root, 0)