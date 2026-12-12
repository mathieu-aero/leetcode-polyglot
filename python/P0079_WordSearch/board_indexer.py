class BoardIndexer(object):
    def __init__(self, board, rows, columns):
        self.board = board
        self.letters_position = {}
        self.where_to_search = []
        self.limits = rows, columns

    def controls(self):
        rows, columns = self.limits
        self.letters_position = {}
        self.where_to_search = []

        for row in range(rows):
            next_row = []
            for column in range(columns):
                letter = self.board[row][column]
                pos = row, column
                if letter in self.letters_position:
                    self.letters_position[letter].append(pos)
                else:
                    self.letters_position[letter] = [pos]
                next_row.append(True)
            self.where_to_search.append(next_row)
