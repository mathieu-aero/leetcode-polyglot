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
