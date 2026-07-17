# Given an integer array, return True if any value appears at least twice in the array, and return False if every element is distinct.
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))

sol = Solution()
print(sol.containsDuplicate([1, 2, 3, 1])) 
print(sol.containsDuplicate([1, 2, 3, 4]))  