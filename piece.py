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


    