import numpy as np
from typing import List

class Solution:
	def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

		l3 = np.concatenate((np.array(nums1),np.array(nums2)))
		l3.sort()
		len = l3.size
		if l3.size % 2 == 0:
			res = (l3[len//2] + l3[len//2 - 1]) / 2
			return res
		else:
			res = l3[len//2]
			return res


s = Solution()
l1 = [1,2]
l2 = [3,4]
res = s.findMedianSortedArrays(l1, l2)
print(res)
