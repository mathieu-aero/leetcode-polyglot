"""
Approach

To solve this problem, I mapped each row of an American keyboard into a dictionary.
For every word in the input list, I convert it to lowercase and initialize
three counters set to the word's length (one per keyboard row).
As I iterate through each character of the word,
I decrement the corresponding row counter.
If any counter reaches 0 by the end of the word,
it means all letters belong to the same row,
and the original word is appended to the result list.

Complexity Analysis

• Time Complexity: O(N x M), where:
    - N is the number of words,
    - M is the average length of a word
    (each character is checked once against fixed-size strings).

• Space Complexity: O(1) auxiliary space, since the keyboard dictionary and
  counters use a constant amount of memory, regardless of input size
  (excluding the output list).
"""

class Solution(object):
    def findWords(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """

        keyboard = {
            1:"qwertyuiop",
            2:"asdfghjkl",
            3:"zxcvbnm"
        }

        result = []
        nbr_of_words = len(words)
        word_nbr = 0

        while word_nbr < nbr_of_words:
            word = words[word_nbr].lower()
            letters = len(word)
            letter = 0
            word_with_first_row = word_with_second_row = word_with_third_row = letters
            while letter < letters:
                if word[letter] in keyboard[1]:
                    word_with_first_row -= 1
                if word[letter] in keyboard[2]:
                      word_with_second_row -= 1
                if word[letter] in keyboard[3]:
                      word_with_third_row -= 1
                letter += 1
            if word_with_first_row == 0 or word_with_second_row == 0 or word_with_third_row == 0:
                result.append(words[word_nbr])
            word_nbr += 1

        return result


if __name__ == "__main__":
    sol = Solution()

    # 1. Standard cases (LeetCode examples)
    assert sol.findWords(["Hello", "Alaska", "Dad", "Peace"]) == ["Alaska", "Dad"], "Failed standard mixed case"
    assert sol.findWords(["omk"]) == [], "Failed no matching word"
    assert sol.findWords(["adsdf", "sfd"]) == ["adsdf", "sfd"], "Failed all matching words"

    # 2. Edge cases: single-letter words (each row)
    assert sol.findWords(["q", "a", "z", "M"]) == ["q", "a", "z", "M"], "Failed single-letter words"

    # 3. Edge cases: case sensitivity (ALL CAPS, all lowercase, mixed)
    assert sol.findWords(["QWERTY", "asdfgh", "ZxCvBnM"]) == ["QWERTY", "asdfgh", "ZxCvBnM"], "Failed case sensitivity"

    # 4. Edge cases: empty input list
    assert sol.findWords([]) == [], "Failed empty list"

    # 5. Edge cases: duplicate words in input
    assert sol.findWords(["Dad", "Dad", "Mom"]) == ["Dad", "Dad"], "Failed duplicate words"

    # 6. Edge cases: repeated letters within the same word
    assert sol.findWords(["aaa", "zzzz", "pppppp"]) == ["aaa", "zzzz", "pppppp"], "Failed repeated characters"

    # 7. Edge cases: only the last letter is on a different row
    assert sol.findWords(["qwertyuiopa", "asdfghjklz"]) == [], "Failed last-character mismatch"

    print("All test cases passed successfully!")
