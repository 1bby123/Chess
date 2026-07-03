from board import Move
def convert_notation_to_png():
    """combines the two moves and outputs the moves in PNG format"""
    pass
def convert_move_to_notation(move: Move, identical_piece_locations: list[tuple] | None = None):
    """
    start with the turn number (1. ) for example
    first letter is the piece, empty if pawn
    second letter is the capture, x if captured, empty if not
    third letter is the destination
    final letter is modifiers: check, checkmate, promotion


    edge cases: same file or same rank, same destination
    need functions for checking file and rank
    need functions for checkmate, check and promotion
    need function to check if a piece is captured

    """
    #start off with the turn number
    move_output = str(move.turn_number) + ". "

    #Then include the piece, exclude if it's a pawn
    if not move.piece_played.name == "Pawn":
        move_output += move.piece_played.name

    #If a piece was captured, add the letter x
    if move.captured_piece:
        move_output += "x"

    #finally, add the destination
    move_output += move.end_square



