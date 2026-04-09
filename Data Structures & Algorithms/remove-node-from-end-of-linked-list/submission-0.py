# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 1) compute length
        length = 0
        temp = head
        while temp:
            length += 1
            temp = temp.next
        pos = length - n + 1

        dummy = ListNode(0, head)
        prev = dummy
        cur = head
        i = 1
        while cur:
            if i == pos:
                prev.next = cur.next  # delete cur
                break
            prev = cur
            cur = cur.next
            i += 1

        return dummy.next
