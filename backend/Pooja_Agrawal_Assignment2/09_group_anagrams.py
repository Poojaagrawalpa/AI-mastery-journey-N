#Given an array of strings, group the anagrams together. You can return the answer in any order.
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for string in strs:
            sorted_str = "".join(sorted(string))
            anagrams[sorted_str].append(string)
        return list(anagrams.values())
    
sol = Solution()
print(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))