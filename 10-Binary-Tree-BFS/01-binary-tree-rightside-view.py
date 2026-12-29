class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        node = root
        depth = 0

        while node:
            if not node.right:
                if depth == len(result):
                    result.append(node.val)

                node = node.left
                depth += 1
            else:
                prev = node.right
                steps = 1

                while prev.left and prev.left != node:
                    prev = prev.left
                    steps += 1

                if not prev.left:
                    if depth == len(result):
                        result.append(node.val)

                    prev.left = node
                    node = node.right
                    depth += 1
                else:
                    prev.left = None
                    node = node.left
                    depth -= steps

        return result