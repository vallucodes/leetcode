class Solution:
	def isPalindrome(self, x: int) -> bool:
		nb_str = str(x)
		reversed_str = nb_str[::-1]
		if reversed_str == nb_str:
			return True
		else:
			return False
