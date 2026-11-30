# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Case where both are non-empty
        cur1 = list1
        cur2 = list2
        res = ListNode()
        head = res
        """
        1. Check
        2. add to res list
        3. Iterate
        """
        while cur1 != None and cur2 != None:
            # cur1 lesser
            if cur1.val < cur2.val:
                res.next = cur1
                cur1 = cur1.next
            # cur2 lesser
            else:
                res.next = cur2
                cur2 = cur2.next
            
            res = res.next
        # Case where list1 is non-empty but list2 is
        if cur1 != None and cur2 == None:
            res.next = cur1
        # Case where list2 is non-empty but list1 is
        if cur2 != None and cur1 == None:
            res.next = cur2

        return head.next