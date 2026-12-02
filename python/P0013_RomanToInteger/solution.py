class Solution(object):

    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """

        romanDict = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        max_loops = len(s)
        nextChar = s[max_loops - 1]
        result = romanDict[nextChar]

        i = max_loops - 2

        while i >= 0:
            currentChar = s[i]
            if currentChar == 'I' and (nextChar == 'V' or nextChar == 'X'):
                result -= 1
            elif currentChar == 'X' and (nextChar == 'L' or nextChar == 'C'):
                result -= 10
            elif currentChar == 'C' and (nextChar == 'D' or nextChar == 'M'):
                result -= 100
            else:
                result += romanDict[s[i]]
            nextChar = currentChar
            i -= 1

        return result


if __name__ == "__main__":
    sol = Solution()

    # Standard and subtractive cases
    assert sol.romanToInt("III") == 3, f"Failed on 'III': expected 3, got {sol.romanToInt('III')}"
    assert sol.romanToInt("LVIII") == 58, f"Failed on 'LVIII': expected 58, got {sol.romanToInt('LVIII')}"
    assert sol.romanToInt("MCMXCIV") == 1994, f"Failed on 'MCMXCIV': expected 1994, got {sol.romanToInt('MCMXCIV')}"

    # Edge cases (single character and subtractive pairs)
    assert sol.romanToInt("I") == 1, f"Failed on 'I': expected 1, got {sol.romanToInt('I')}"
    assert sol.romanToInt("IV") == 4, f"Failed on 'IV': expected 4, got {sol.romanToInt('IV')}"
    assert sol.romanToInt("IX") == 9, f"Failed on 'IX': expected 9, got {sol.romanToInt('IX')}"
    assert sol.romanToInt("XL") == 40, f"Failed on 'XL': expected 40, got {sol.romanToInt('XL')}"
    assert sol.romanToInt("XC") == 90, f"Failed on 'XC': expected 90, got {sol.romanToInt('XC')}"
    assert sol.romanToInt("CD") == 400, f"Failed on 'CD': expected 400, got {sol.romanToInt('CD')}"
    assert sol.romanToInt("CM") == 900, f"Failed on 'CM': expected 900, got {sol.romanToInt('CM')}"

    print("All tests passed successfully!")

