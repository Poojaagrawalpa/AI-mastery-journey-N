#Convert a given space-separated string into CamelCase.
class Solution:
    def convertToCamelCase(self, s: str) -> str:
        words = s.split()
        if not words:
            return ""
        pascal_case = "".join(word.capitalize() for word in words)
        return pascal_case[0].lower() + pascal_case[1:]
    
sol = Solution()
print(sol.convertToCamelCase("I get wet wet when it rains"))