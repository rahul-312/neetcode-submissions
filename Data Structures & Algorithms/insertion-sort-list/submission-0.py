# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals =[]
        cur = head
        while cur:
            vals.append(cur.val)
            cur = cur.next
        vals.sort()
        cur= head
        for v in vals:
            cur.val = v
            cur = cur.next
        return head