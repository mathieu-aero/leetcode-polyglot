class BoardGenerator(object):
    def __init__(self, nbr_of_rows, nbr_of_columns, data):
        self.rows = nbr_of_rows
        self.columns = nbr_of_columns
        self.board = []
        self.data = data

    def generate_board(self):
        for i in range(self.rows):
            next_row = []
            for j in range(self.columns):
                next_row.append(self.data[i][j])
            self.board.append(next_row)

        return self.board
