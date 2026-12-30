class Solution:
    def deleteNode(self, root, key):
        dummy = TreeNode(0)
        dummy.left = root
        parent, node = dummy, root

        while node and node.val != key:
            parent = node
            node = node.left if key < node.val else node.right

        if not node:
            return root

        if not node.left:
            replacement = node.right
        elif not node.right:
            replacement = node.left
        else:
            successor = node.right
            while successor.left:
                successor = successor.left

            successor.left = node.left
            replacement = node.right

        if parent.left == node:
            parent.left = replacement
        else:
            parent.right = replacement

        return dummy.left