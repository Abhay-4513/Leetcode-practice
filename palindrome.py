#Given an integer x, return true if x is a palindrome, and false otherwise.
class Solution:    
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]


# Another way to solve 
# class Solution:
#     def isPalindrome(self,x):

#         if x < 0 or (x % 10 == 0 and x != 0):
#             return False

#         revr = 0
#         while x > revr:
#             revr = revr * 10 + x % 10
#             x//=10

#         return x == revr  or x == revr//10

# s = Solution()
# print(s.isPalindrome(12345654321))
