class Piece:
    def __init__(self, name, notation, moveVectors, colour, slides):
        self.name = name
        self.notation = notation
        self.moveVectors = moveVectors
        self.colour = colour
        self.slides = slides
        self.hasMoved = False

