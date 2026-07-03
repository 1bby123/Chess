from dataclasses import dataclass
from player import Player
from piece import Piece
from collections import deque

@dataclass
class Move:
    """dataclass for representing a chess move"""
    turn_number: int
    player: Player
    piece_played : Piece
    start_square : str
    end_square : str
    captured_piece : Piece| None
    promoted_to : Piece | None
    is_castling : bool = False
    is_check : bool = False
    is_checkmate : bool = False


class Board:
    def __init__(self):
        self.pieces = []
        #initialises a default chess board
        self.state = self.initialiseBoard() 
        self.move = Move
        self.move_history = deque()

    def initialisePieces(self):
        pass



    def initialiseBoard(self):
        self.initialisePawns()

    def initialisePawns(self):
        """helper method to initialise pawns on both sides"""
        top_pawn_row = self.state[1]
        bottom_pawn_row = self.state[-2]
        for i in range(len(top_pawn_row)):
            pass 
