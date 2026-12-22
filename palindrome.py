#Given an integer x, return true if x is a palindrome, and false otherwise.
class Solution:    
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]
