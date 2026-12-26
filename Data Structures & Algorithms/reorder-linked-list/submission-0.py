# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # slow and fast pointer to break list into 2 
        slow = head
        fast = head 
        while fast.next and fast.next.next:
            slow = slow.next 
            fast = fast.next.next 
        
        # slow point at mid(4), fast point at the end (6)

        # print(slow.val, fast.val)
        # break link list 
        second = slow.next #[4,5,6]
        slow.next = None 

        # Step 2: reverse slow
        prev = None 
        curr = second # [4,5,6]
        while curr:
            next_node = curr.next 
            curr.next = prev 
            prev = curr 
            # curr.next = next_node # wrong: - curr.next = next_node：修改当前节点的连接关系,
            curr = next_node 
        # print(prev.val,prev.next)[8,4]

        first = head 
        second = prev 
        while second:
            first_next = first.next 
            second_next = second.next 

            first.next = second
            second.next = first_next 
            # first.next = second_next

            first = first_next
            second = second_next

        # return head