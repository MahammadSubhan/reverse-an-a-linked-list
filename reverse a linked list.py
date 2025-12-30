class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        st=[]
        temp=head
        while temp!=None:
            st.append(temp.val)
            temp=temp.next
        temp=head
        while temp!=None:
            temp.val=st.pop()
            temp=temp.next
        return head
    