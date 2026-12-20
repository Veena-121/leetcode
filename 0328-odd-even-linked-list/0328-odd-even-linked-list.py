# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # if not head or not head.next:
        #     return head
        # listt=[]
        # curr = head
        # while curr:
        #     listt.append(curr.val)
        #     curr = curr.next.next if curr.next else None

        # curr=head.next
        # while curr:
        #     listt.append(curr.val)
        #     curr = curr.next.next if curr.next else None


        # curr=head
        # ind=0
        # while curr:
        #     curr.val = listt[ind]
        #     curr=curr.next
        #     ind+=1
        # return head


        # if not head or not head.next:
        #      return head
        # odd=head
        # even =head.next
        # even_head =even

        # while even and even.next:
        #     odd.next=odd.next.next
        #     odd=odd.next
        #     even.next=even.next.next
        #     even=even.next
        # odd.next=even_head

        # return head

        if not head or not head.next:
            return head
        odd=head
        even_head=head.next
        even=even_head

        while even and even.next:
            odd.next=odd.next.next
            odd=odd.next
            even.next=even.next.next
            even=even.next
        odd.next=even_head

        return head
        

        