class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        i = 0
        max_range_s = len(s)
        max_range_t = len(t)
        s_to_t = {}
        t_to_s = {}
        can_be_isomorphic = True

        if max_range_s == max_range_t:

            while i < max_range_s and can_be_isomorphic:
                if s[i] in s_to_t:
                    if s_to_t[s[i]] != t[i]:
                        can_be_isomorphic = False
                else:
                    s_to_t[s[i]] = t[i]

                if t[i] in t_to_s:
                    if t_to_s[t[i]] != s[i]:
                        can_be_isomorphic = False
                else:
                    t_to_s[t[i]] = s[i]
                i += 1
        else:
            can_be_isomorphic = False

        return can_be_isomorphic


if __name__ == "__main__":
    sol = Solution()

    # Basic LeetCode examples
    assert sol.isIsomorphic("egg", "add") is True
    assert sol.isIsomorphic("foo", "bar") is False
    assert sol.isIsomorphic("paper", "title") is True

    # Two-way mapping trap (two letters in s mapping to the same letter in t)
    assert sol.isIsomorphic("badc", "baba") is False

    # Different lengths
    assert sol.isIsomorphic("ab", "abc") is False

    # Edge cases (empty strings or single character)
    assert sol.isIsomorphic("", "") is True
    assert sol.isIsomorphic("a", "b") is True

    print("All tests passed successfully!")
