class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        odd = head
        even = even_head = head.next

        while even and even.next:
            odd.next = odd = even.next
            even.next = even = odd.next

        odd.next = even_head
        return head