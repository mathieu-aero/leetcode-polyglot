class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """

        i = 0
        k = 0

        magazine_max_range = len(magazine)
        ransom_max_range = len(ransomNote)

        magazine_letters = {}

        can_use_letters = True

        for i in range(magazine_max_range):
            if magazine[i] in magazine_letters:
                magazine_letters[magazine[i]] += 1
            else:
                magazine_letters[magazine[i]] = 1

        while k < ransom_max_range and can_use_letters:
            if ransomNote[k] in magazine_letters:
                magazine_letters[ransomNote[k]] -= 1
                if magazine_letters[ransomNote[k]] == 0:
                    del magazine_letters[ransomNote[k]]
            else:
                can_use_letters = False
            k += 1

        return can_use_letters


if __name__ == "__main__":
    sol = Solution()

    # Example 1: single character mismatch
    assert sol.canConstruct("a", "b") is False, "Failed on 'a' from 'b'"

    # Example 2: insufficient duplicate letters
    assert sol.canConstruct("aa", "ab") is False, "Failed on 'aa' from 'ab'"

    # Example 3: sufficient duplicate letters
    assert sol.canConstruct("aa", "aab") is True, "Failed on 'aa' from 'aab'"

    # Out of order characters
    assert sol.canConstruct("abc", "cba") is True, "Failed on reversed characters"

    # Magazine shorter than ransomNote
    assert sol.canConstruct("abcd", "abc") is False, "Failed when magazine is shorter"

    # Identical strings
    assert sol.canConstruct("hello", "hello") is True, "Failed on identical strings"

    print("All tests passed successfully!")
