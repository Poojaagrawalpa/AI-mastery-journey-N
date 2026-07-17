#Check if a string is a palindrome after removing non-alphanumeric characters and ignoring the case.
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(char.lower() for char in s if char.isalnum())
        return cleaned == cleaned[::-1]
    
sol = Solution()
print(sol.isPalindrome("A man, a plan, a canal: Panama"))