class Piece:
    def __init__(self, name, notation, moveVectors, colour, slides):
        self.name = name
        self.notation = notation
        self.moveVectors = moveVectors
        self.colour = colour
        self.slides = slides
        self.hasMoved = False

class Pawn(Piece):
    def __init__(self, colour):
        super().__init__(
            name = "Pawn",
            notation = "",
            moveVectors = [],
            colour = colour,
            slides = False,
        )
        self.enPassantVulnerable = False
        self.isPromoted = False

class Knight(Piece):
    def __init__(self, colour):
        super().__init__(
            name = "Knight",
            notation = "N",
            moveVectors = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)],
            colour = colour,
            slides = False,
        )

class Bishop(Piece):
    def __init__(self, colour):
        super().__init__(
            name = "Bishop",
            notation = "B",
            moveVectors = [(1, 1), (1, -1), (-1, 1), (-1, -1)],
            colour = colour,
            slides = True,
        )

class Rook(Piece):
    def __init__(self, colour):
        super().__init__(
            name = "Rook",
            notation = "R",
            moveVectors = [(0, 1), (0, -1), (1, 0), (-1, 0)],
            colour = colour,
            slides = True,
        )
        self.hasCastled = False

class Queen(Piece):
    def __init__(self, colour):
        super().__init__(
            name = "Queen",
            notation = "Q",
            moveVectors = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)],
            colour = colour,
            slides = True,
        )

class King(Piece):
    def __init__(self, colour):
        super().__init__(
            name = "King",
            notation = "K",
            moveVectors = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)],
            colour = colour,
            slides = False,
        )
        self.hasCastled = False