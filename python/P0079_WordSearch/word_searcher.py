class WordSearcher(object):
    def __init__(self, board, where_to_search, word, limits):
        self.board = board
        self.where_to_search = where_to_search
        self.word = word
        self.limits = limits

    def search(self, coordinates, remaining):
        i, j = coordinates
        max_rows, max_columns = self.limits

        if remaining == 0:
            result = True
        else:
            pointing_letter = self.word[len(self.word) - remaining]
            if (i < 0 or
                    i > max_rows - 1 or
                    j < 0 or j > max_columns - 1 or
                    not self.where_to_search[i][j] or
                    self.board[i][j] != pointing_letter):
                result = False
            else:
                self.where_to_search[i][j] = False
                left_side_coordinates = i - 1, j
                right_side_coordinates = i + 1, j
                upper_side_coordinates = i, j - 1
                lower_side_coordinates = i, j + 1
                if self.search(left_side_coordinates, remaining - 1) or \
                        self.search(right_side_coordinates, remaining - 1) or \
                        self.search(upper_side_coordinates, remaining - 1) or \
                        self.search(lower_side_coordinates, remaining - 1):
                    result = True
                else:
                    self.where_to_search[i][j] = True
                    result = False
        return result
