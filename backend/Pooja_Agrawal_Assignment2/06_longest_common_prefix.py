#Given an array of strings, find the longest common prefix string shared among all of them.
class Solution6:
    def longestCommonPrefix(self, arr: List[str]) -> str:
        if not arr:
            return "-1"
        arr.sort()
        first, last = arr[0], arr[-1]
        i = 0
        while i < len(first) and i < len(last) and first[i] == last[i]:
            i += 1
        return first[:i] if i > 0 else "-1"
    
sol = Solution6()
print(sol.longestCommonPrefix(["geeks", "geek", "geezer"]))