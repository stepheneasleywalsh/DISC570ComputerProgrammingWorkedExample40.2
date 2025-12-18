class rightTriangle:
    name = "Right-Angled Triangle"
    opposite = 0
    adjacent = 0

    def calculateHypotenuse(self):
        h = (self.opposite**2+self.adjacent**2)**0.5
        return h


myTriangle = rightTriangle()
myTriangle.opposite = 3
myTriangle.adjacent = 4

print(myTriangle.calculateHypotenuse())