from dataclasses import dataclass
from player import Player
from piece import Piece, Pawn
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
        self.state = [[None for _ in range(8)] for _ in range(8)]
        self.move = Move
        self.move_history = deque()

    def initialisePieces(self):
        self.initialisePawns()
        #self.initialiseBacklinePieces()



    def initialiseBoard(self):
        self.initialisePieces()


    def initialisePawns(self):
        """helper method to initialise pawns on both sides for a given row"""
        top_row = self.state[1]
        bottom_row = self.state[-2]
        for i in range(len(top_row)):
            pawn = Pawn("Black")
            self.state[1][i] = pawn

    def prettyPrintBoard(self):
        for i in range(8):
            self.prettyPrintRow(self.state[i])
            
    def prettyPrintRow(self, row):
        res = ""
        for piece in row:
            if piece:
                res += piece.name + " "
            else:
                res +="|_|"
        print(res.strip())
    
    def initialiseBacklinePieces(self):
        """helper method to initalise the back line of pieces for a given row"""
        pass

board = Board()
board.initialiseBoard()
board.prettyPrintBoard()