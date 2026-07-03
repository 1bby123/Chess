from piece import Piece

#utility  module for converting from chess notation to tuple indices
def convert_square_to_coordinates(square: str):
    file_map = {
        "a": 0, "b": 1, "c": 2,
        "d": 3, "e": 4, "f": 5,
        "g": 6, "h": 7
    }
    converted_file = int(file_map[square[0]])
    converted_rank = 8 - int(square[1])
    return (converted_rank, converted_file)

def check_for_same_board_line(piece_played: Piece, board_line: list[tuple]):
    return board_line.count(piece_played) > 1
    
