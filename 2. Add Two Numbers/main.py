from typing import Optional

# Definition for singly-linked list.
class ListNode:
	def __init__(self, val=0, next=None):
		self.val = val
		self.next = next

class Solution:
	def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
		# ListNode res
		l1_value = l2_value = 0
		current = l1
		i = 1
		while current:
			l1_value = current.val * i + l1_value
			current = current.next
			i *=10
		i = 1
		current = l2
		while current:
			l2_value = current.val * i + l2_value
			current = current.next
			i *=10
		res = l1_value + l2_value

		print(res)

		dummy = ListNode(0)
		current = dummy

		while res >= 0:
			print("saving: ", res % 10)
			current.next = ListNode(res % 10)
			res //= 10
			current = current.next
			if res == 0:
				break
		return dummy.next

s = Solution()
l1 = ListNode(0)
l2 = ListNode(0)
result = s.addTwoNumbers(l1, l2)

while result:
	print(result.val)
	result = result.next
