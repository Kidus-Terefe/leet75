class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow = head
        fast = head

        while fast:
            slow = slow.next
            fast = fast.next.next

        prev = None

        while slow:
            next_node = slow.next
            slow.next = prev
            prev = slow
            slow = next_node

        maximum = 0

        while prev:
            maximum = max(maximum, head.val + prev.val)
            head = head.next
            prev = prev.next

        return maximum