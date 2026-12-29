class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        q = deque([root])
        max_sum = float("-inf")
        ans = level = 1

        while q:
            total = 0

            for _ in range(len(q)):
                node = q.popleft()
                total += node.val

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if total > max_sum:
                max_sum = total
                ans = level

            level += 1

        return ans