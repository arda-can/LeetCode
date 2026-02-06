# Problem: 2. Add Two Numbers
# Difficulty: Medium
# Link: https://leetcode.com/problems/add-two-numbers/

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode(0)
        curr = dummy
        carry = 0
        
        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            
            total = val1 + val2 + carry
            carry = total // 10
            new_digit = total % 10
            
            curr.next = ListNode(new_digit)
            curr = curr.next
            
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            
        return dummy.next

# --- TEST YARDIMCI FONKSİYONLARI ---
def list_to_linked_list(arr):
    dummy = ListNode(0)
    curr = dummy
    for val in arr:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next

def linked_list_to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

# --- ÖRNEKLERİN ÇALIŞTIRILMASI ---
if __name__ == "__main__":
    sol = Solution()
    
    # Example 1
    l1 = list_to_linked_list([2, 4, 3])
    l2 = list_to_linked_list([5, 6, 4])
    print(f"Example 1 Output: {linked_list_to_list(sol.addTwoNumbers(l1, l2))}") # Beklenen: [7, 0, 8]

    # Example 2
    l1 = list_to_linked_list([0])
    l2 = list_to_linked_list([0])
    print(f"Example 2 Output: {linked_list_to_list(sol.addTwoNumbers(l1, l2))}") # Beklenen: [0]

    # Example 3
    l1 = list_to_linked_list([9, 9, 9, 9, 9, 9, 9])
    l2 = list_to_linked_list([9, 9, 9, 9])
    print(f"Example 3 Output: {linked_list_to_list(sol.addTwoNumbers(l1, l2))}") # Beklenen: [8, 9, 9, 9, 0, 0, 0, 1]