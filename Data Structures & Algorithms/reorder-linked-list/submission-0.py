# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        mid=self.findMid(head)
        prev, curr= None, mid
        while curr:
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node
        second_half=prev
        first_half=head
        while second_half.next:
            temp1=first_half.next
            temp2=second_half.next

            first_half.next=second_half
            second_half.next=temp1

            first_half=temp1
            second_half=temp2
        
            

    def findMid(self, head):
        slow, fast= head, head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        return slow