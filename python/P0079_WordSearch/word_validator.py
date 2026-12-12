class WordValidator(object):
    def __init__(self, word, letters_position):
        self.word = word
        self.letters_position = letters_position

    def is_valid(self):
        letters_in_word = list(set(self.word))
        k = 0
        max_letters_in_word = len(letters_in_word)
        searching_path_makes_sense = True

        while k < max_letters_in_word and searching_path_makes_sense:
            letter = letters_in_word[k]
            if letter not in self.letters_position or self.word.count(letter) > len(self.letters_position[letter]):
                searching_path_makes_sense = False
            k += 1

        return searching_path_makes_sense

    def optimize_word(self):
        if len(self.letters_position[self.word[-1]]) < len(self.letters_position[self.word[0]]):
            self.word = self.word[::-1]

        return self.word
