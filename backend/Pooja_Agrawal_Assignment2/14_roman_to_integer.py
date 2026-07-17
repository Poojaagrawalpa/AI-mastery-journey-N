#Convert a given Roman numeral string (e.g, "LVIII") into an integer.class Solution14:
class Solution:
    def romanToInt(self, s):
        roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        prev_value = 0
        for char in reversed(s):
            curr_value = roman[char]
            if curr_value >= prev_value:
                total += curr_value
            else:
                total -= curr_value
            prev_value = curr_value
        return total

# Run and print
sol = Solution()
print(sol.romanToInt("LVIII"))  # Prints: 58