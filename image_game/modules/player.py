class player():
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.input = {'a': 0, 'd': 0}
        self.__force = [0, 0]
        self.__friction = 0.9
        
    def update(self, input : dict = {'a': 0, 'd': 0}):
        self.input = input
        self.x += self.__force[0]
        self.y += self.__force[1]
        self.__force[0] *= 0.9
        self.__force[1] *= 0.9
        
    def move(self, speed):
        self.__force[0] = ((self.input['d'] == 1) - (self.input['a'] == 1)) * speed