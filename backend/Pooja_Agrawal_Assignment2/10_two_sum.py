#Find indices of two numbers in an array that add up to a target.
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], index]
            seen[num] = index
            return []

sol = Solution()
print(sol.twoSum([2, 7, 11, 15], 9))