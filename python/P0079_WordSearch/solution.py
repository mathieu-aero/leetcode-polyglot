import board_generator
import board_indexer
import word_validator
import word_searcher


class Solution(object):
    def __init__(self, word, data):
        self.word = word
        self.data = data

        nbr_of_rows = len(self.data)
        nbr_of_columns = len(self.data[0])

        generator = board_generator.BoardGenerator(nbr_of_rows, nbr_of_columns, self.data)
        self.board = generator.generate_board()

        self.indexer_generator = board_indexer.BoardIndexer(self.board, nbr_of_rows, nbr_of_columns)
        self.indexer_generator.controls()

        self.word_studied = word_validator.WordValidator(word, self.indexer_generator.letters_position)

    def check(self):
        a_path_exists = False
        if self.word_studied.is_valid():
            word_studied = self.word_studied.optimize_word()
            letter = word_studied[0]

            i = 0
            max_occurrences = len(self.indexer_generator.letters_position[letter])
            remaining = len(word_studied)

            testing_next_occurrence = True

            searcher_generator = word_searcher.WordSearcher(self.board,
                                                            self.indexer_generator.where_to_search,
                                                            word_studied,
                                                            self.indexer_generator.limits)

            while i < max_occurrences and testing_next_occurrence:
                coordinates = self.indexer_generator.letters_position[letter][i]
                if searcher_generator.search(coordinates, remaining):
                    a_path_exists = True
                    testing_next_occurrence = False
                else:
                    i += 1

        return a_path_exists


if __name__ == "__main__":
    scenarios = [
        # 1. Standard path with direction changes
        (
            "ABCCED",
            [
                ["A", "B", "C", "E"],
                ["S", "F", "C", "S"],
                ["A", "D", "E", "E"]
            ]
        ),
        # 2. Backtracking scenario (must avoid reusing the same 'B')
        (
            "ABCB",
            [
                ["A", "B", "C", "E"],
                ["S", "F", "C", "S"],
                ["A", "D", "E", "E"]
            ]
        ),
        # 3. Rare suffix scenario (triggers word reversal optimization)
        (
            "AAAAAAAAAB",
            [
                ["A", "A", "A", "A"],
                ["A", "A", "A", "A"],
                ["A", "A", "A", "B"]
            ]
        ),
        # 4. Impossible word scenario (stopped early by WordValidator)
        (
            "AAAB",
            [
                ["A", "A"],
                ["C", "B"]
            ]
        ),
        # 5. Full board traversal (snake path)
        (
            "ABCFIHGDE",
            [
                ["A", "B", "C"],
                ["D", "E", "F"],
                ["G", "H", "I"]
            ]
        )
    ]

    for index, (target_word, grid_data) in enumerate(scenarios, start=1):
        print(f"--- Scenario {index}: searching '{target_word}' ---")
        for row in grid_data:
            print("  ", " ".join(row))

        sol = Solution(target_word, grid_data)
        found = sol.check()
        print(f"Result: {found}\n")
