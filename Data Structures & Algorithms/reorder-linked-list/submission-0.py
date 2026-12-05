# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. Caculate the mid, Split the linked list: 
        slow, fast = head, head 
        while fast.next and fast.next.next: 
            slow = slow.next 
            fast = fast.next.next 
        secound_half = slow.next 
        slow.next = None

        # 2. Reverse the secoud half of the link list
        prev = None
        curr = secound_half

        while curr: 
            next = curr.next
            curr.next = prev

            prev = curr    
            curr = next
        
        # 3 Merge the resulsts together 
        first, second = head, prev
        while second:
            next_first = first.next
            next_second = second.next

            first.next = second
            second.next = next_first

            first = next_first
            second = next_second
        